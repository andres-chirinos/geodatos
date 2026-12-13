---
type: "Dataset"
title: "Inscripción y Certificación de Registros y Nacimiento por Sexo (0 a más años) 2017_ Bolivia"
description: "El mapa muestra la cantidad de inscripciones y certificaciones de registros y nacimientos por sexo comprendida de 0 a más años a nivel departamental. haciendo un total por sexo masculino de 92.754 y femenino de 88.596, con un total de 181.350. El total por departamento es: Santa Cruz de 50.299, La…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_registro_nacimiento_oep2017"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_registro_nacimiento_oep2017)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_registro_nacimiento_oep2017/metadata.json"
    title: "Metadatos de geonode:registro_nacimiento_oep2017 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_registro_nacimiento_oep2017/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Inscripción y Certificación de Registros y Nacimiento por Sexo (0 a más años) 2017_ Bolivia"
    alt_label:
      - "geonode:registro_nacimiento_oep2017"
      - "geodatosbolivia_presidencia_geobolivia_geonode_registro_nacimiento_oep2017"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_registro_nacimiento_oep2017/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2400944
      sha256: "0afc5352a9f7fcd850b232900eae597967c4e3748c2cdfece5a2c34b8a8e27ac"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_registro_nacimiento_oep2017/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4918514
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_registro_nacimiento_oep2017/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 189725
      sha256: "2389976ff62a878a996337ead4ed3a38a109e5d7808a8fb9e84999d830b3dad9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_registro_nacimiento_oep2017/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_registro_nacimiento_oep2017/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_registro_nacimiento_oep2017/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# Inscripción y Certificación de Registros y Nacimiento por Sexo (0 a más años) 2017_ Bolivia

El mapa muestra la cantidad de inscripciones y certificaciones de registros y nacimientos por sexo comprendida de 0 a más años a nivel departamental. haciendo un total por sexo masculino de 92.754 y femenino de 88.596, con un total de 181.350. El total por departamento es: Santa Cruz de 50.299, La Paz de 41.875, Cochabamba 35.202, Beni 13.540, Potosí 12.197, Tarija 10.327, Oruro 9.340, Chuquisaca 6.678, Pando 1.892. Información obtenida de la rendición de cuentas del Órgano Electoral Plurinacional en base a los reportes de las direcciones departamentales, con datos a octubre de 2017.

## Ficha técnica

- **Capa original:** `geonode:registro_nacimiento_oep2017`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_registro_nacimiento_oep2017`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_registro_nacimiento_oep2017)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_registro_nacimiento_oep2017/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_registro_nacimiento_oep2017) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_registro_nacimiento_oep2017`).
[^metadata]: Metadatos de geonode:registro_nacimiento_oep2017 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_registro_nacimiento_oep2017/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_registro_nacimiento_oep2017/datapackage.json`).
