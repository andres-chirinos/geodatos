---
type: "Dataset"
title: "Registros de Nacimiento por Grupo Etario de 0 a 12 años a Octubre 2017, Bolivia"
description: "Información geoespacial de la cantidad de registros de nacimientos por grupo etario de 0 a 12 años a nivel departamental, cumpliendo con la disposición del artículo 59, IV de la Constitución, que reconoce el derecho de los niños y adolescentes a la Identidad, el Servicio de Registro Cívico (SERECI)…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_nacimientos0a12_oep2017_4f963c35"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_nacimientos0a12_oep2017_4f963c35)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_nacimientos0a12_oep2017_4f963c35/metadata.json"
    title: "Metadatos de geonode:nacimientos0a12_oep2017_4f963c35 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_nacimientos0a12_oep2017_4f963c35/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Registros de Nacimiento por Grupo Etario de 0 a 12 años a Octubre 2017, Bolivia"
    alt_label:
      - "geonode:nacimientos0a12_oep2017_4f963c35"
      - "geodatosbolivia_planificacion_geobolivia_geonode_nacimientos0a12_oep2017_4f963c35"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_nacimientos0a12_oep2017_4f963c35/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1759236
      sha256: "aa382fd8e678f30392a5cdc37e3a18798b069d0e757f54c26853253a2b208b93"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_nacimientos0a12_oep2017_4f963c35/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4918664
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_nacimientos0a12_oep2017_4f963c35/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 190431
      sha256: "f084f4fd3d846e9abbc6babc843aa864e672bf651cea4582ff8c5fcb63cba3ad"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_nacimientos0a12_oep2017_4f963c35/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_nacimientos0a12_oep2017_4f963c35/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_nacimientos0a12_oep2017_4f963c35/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# Registros de Nacimiento por Grupo Etario de 0 a 12 años a Octubre 2017, Bolivia

Información geoespacial de la cantidad de registros de nacimientos por grupo etario de 0 a 12 años a nivel departamental, cumpliendo con la disposición del artículo 59, IV de la Constitución, que reconoce el derecho de los niños y adolescentes a la Identidad, el Servicio de Registro Cívico (SERECI), a través de las Oficialías de Registro Civil de los nueve departamentos, inscribió los nacimientos y emitió certificación gratuita de los mismos a niñas y niños en todo el territorio nacional, todo recién nacido debe gozar de su derecho a la identidad, los resultados por departamento fueron: Santa Cruz 49.618, La Paz 40.862, Cochabamba 34.570, Beni 12.996, Potosí 11.718, Tarija 9.848, Oruro 9.164, Chuquisaca 6.482, Pando 1.823, haciendo un total de Niños (as) de 0 a 1 años de 146.196, de Niños (as) de 1 a 12 años de 30.885, y el Total departamental es 177.081. Información obtenida de la rendición de cuentas del Órgano Electoral Plurinacional en base a los reportes de las Direcciones Departamentales, con datos a octubre de 2017.

## Ficha técnica

- **Capa original:** `geonode:nacimientos0a12_oep2017_4f963c35`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_nacimientos0a12_oep2017_4f963c35`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_nacimientos0a12_oep2017_4f963c35)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_nacimientos0a12_oep2017_4f963c35/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_nacimientos0a12_oep2017_4f963c35) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_nacimientos0a12_oep2017_4f963c35`).
[^metadata]: Metadatos de geonode:nacimientos0a12_oep2017_4f963c35 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_nacimientos0a12_oep2017_4f963c35/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_nacimientos0a12_oep2017_4f963c35/datapackage.json`).
