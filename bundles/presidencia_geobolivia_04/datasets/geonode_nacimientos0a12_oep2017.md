---
type: "Dataset"
title: "Registros de Nacimiento por Grupo Etario de 0 a 12 años a Octubre 2017_ Bolivia"
description: "El mapa muestra la cantidad de registros de nacimientos por grupo etario de 0 a 12 años a nivel departamental, cumpliendo con la disposición del artículo 59, IV de la Constitución, que reconoce el derecho de los niños y adolescentes a la Identidad, el Servicio de Registro Cívico (SERECI), a través…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_nacimientos0a12_oep2017"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_nacimientos0a12_oep2017)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_nacimientos0a12_oep2017/metadata.json"
    title: "Metadatos de geonode:nacimientos0a12_oep2017 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_nacimientos0a12_oep2017/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Registros de Nacimiento por Grupo Etario de 0 a 12 años a Octubre 2017_ Bolivia"
    alt_label:
      - "geonode:nacimientos0a12_oep2017"
      - "geodatosbolivia_presidencia_geobolivia_geonode_nacimientos0a12_oep2017"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_nacimientos0a12_oep2017/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2400960
      sha256: "d3af820e8d253a18e2c4bc199302cc053074628e2f1b717f52e378fc87b00670"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_nacimientos0a12_oep2017/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4918547
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_nacimientos0a12_oep2017/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 190431
      sha256: "f084f4fd3d846e9abbc6babc843aa864e672bf651cea4582ff8c5fcb63cba3ad"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_nacimientos0a12_oep2017/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_nacimientos0a12_oep2017/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_nacimientos0a12_oep2017/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# Registros de Nacimiento por Grupo Etario de 0 a 12 años a Octubre 2017_ Bolivia

El mapa muestra la cantidad de registros de nacimientos por grupo etario de 0 a 12 años a nivel departamental, cumpliendo con la disposición del artículo 59, IV de la Constitución, que reconoce el derecho de los niños y adolescentes a la Identidad, el Servicio de Registro Cívico (SERECI), a través de las Oficialías de Registro Civil de los nueve departamentos, inscribió los nacimientos y emitió certificación gratuita de los mismos a niñas y niños en todo el territorio nacional, todo recién nacido debe gozar de su derecho a la identidad, los resultados por departamento fueron: Santa Cruz 49.618, La Paz 40.862, Cochabamba 34.570, Beni 12.996, Potosí 11.718, Tarija 9.848, Oruro 9.164, Chuquisaca 6.482, Pando 1.823, haciendo un total de Niños (as) de 0 a 1 años de 146.196, de Niños (as) de 1 a 12 años de 30.885, y el Total departamental es 177.081. Información obtenida de la rendición de cuentas del Órgano Electoral Plurinacional en base a los reportes de las Direcciones Departamentales, con datos a octubre de 2017.

## Ficha técnica

- **Capa original:** `geonode:nacimientos0a12_oep2017`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_nacimientos0a12_oep2017`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_nacimientos0a12_oep2017)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_nacimientos0a12_oep2017/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_nacimientos0a12_oep2017) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_nacimientos0a12_oep2017`).
[^metadata]: Metadatos de geonode:nacimientos0a12_oep2017 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_nacimientos0a12_oep2017/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_nacimientos0a12_oep2017/datapackage.json`).
