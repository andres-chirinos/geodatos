---
type: "Dataset"
title: "Registro de Nacimiento por Tramos de Edad_ Bolivia 2018"
description: "El mapa muestra el total del registros de nacimientos por tramos de edad por departamentos durante la gestión 2018, los tramos son: 0 a 1 año niños y niñas, de 1 a 12 años niños y niñas, de 12 a 18 años adolescentes, de 18 a 60 mayores y de 60 a más mayores. Santa Cruz con 44.717, La Paz con 40.926…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_registro_nacimiento_edad2018_oep"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_registro_nacimiento_edad2018_oep)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_registro_nacimiento_edad2018_oep/metadata.json"
    title: "Metadatos de geonode:registro_nacimiento_edad2018_oep en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_registro_nacimiento_edad2018_oep/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Registro de Nacimiento por Tramos de Edad_ Bolivia 2018"
    alt_label:
      - "geonode:registro_nacimiento_edad2018_oep"
      - "geodatosbolivia_presidencia_geobolivia_geonode_registro_nacimiento_edad2018_oep"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_registro_nacimiento_edad2018_oep/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2401426
      sha256: "678b8708037eb69f1e3418b67323d643585dc80b0f2f84c0f0fe2f96bbc80d23"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_registro_nacimiento_edad2018_oep/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4919051
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_registro_nacimiento_edad2018_oep/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 196968
      sha256: "2b4de5590752d9c7cf4cbcb7d3c5d132fb0f193521229160c57e6749c3616668"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_registro_nacimiento_edad2018_oep/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_registro_nacimiento_edad2018_oep/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_registro_nacimiento_edad2018_oep/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# Registro de Nacimiento por Tramos de Edad_ Bolivia 2018

El mapa muestra el total del registros de nacimientos por tramos de edad por departamentos durante la gestión 2018, los tramos son: 0 a 1 año niños y niñas, de 1 a 12 años niños y niñas, de 12 a 18 años adolescentes, de 18 a 60 mayores y de 60 a más mayores. Santa Cruz con 44.717, La Paz con 40.926, Cochabamba 29.636, Potosí 11.623, Tarija 8.456, Oruro 8.226, Beni 8.145, Chuquisaca 6.127, Pando 1.949, información obtenida del Órgano Electoral Plurinacional de Bolivia al 12 de noviembre de 2018.

## Ficha técnica

- **Capa original:** `geonode:registro_nacimiento_edad2018_oep`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_registro_nacimiento_edad2018_oep`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_registro_nacimiento_edad2018_oep)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_registro_nacimiento_edad2018_oep/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_registro_nacimiento_edad2018_oep) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_registro_nacimiento_edad2018_oep`).
[^metadata]: Metadatos de geonode:registro_nacimiento_edad2018_oep en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_registro_nacimiento_edad2018_oep/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_registro_nacimiento_edad2018_oep/datapackage.json`).
