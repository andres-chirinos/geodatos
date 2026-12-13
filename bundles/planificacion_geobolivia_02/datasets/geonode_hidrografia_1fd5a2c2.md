---
type: "Dataset"
title: "PDC Cuenca Alta del río La Paz - Hidrografía (2021)"
description: "Información geoespacial de los ríos principales, secundarios y quebradas que conforman la Cuenca Alta del Río La Paz, elaborado y digitalizado en el año 2021, en base a información proporcionada por la GAM La Paz y complementado por los otros municipios La escala de trabajo fue de 1:50.000. Este da…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_hidrografia_1fd5a2c2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_hidrografia_1fd5a2c2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hidrografia_1fd5a2c2/metadata.json"
    title: "Metadatos de geonode:hidrografia_1fd5a2c2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hidrografia_1fd5a2c2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "PDC Cuenca Alta del río La Paz - Hidrografía (2021)"
    alt_label:
      - "geonode:hidrografia_1fd5a2c2"
      - "geodatosbolivia_planificacion_geobolivia_geonode_hidrografia_1fd5a2c2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_hidrografia_1fd5a2c2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 161440
      sha256: "3dde8dbc2ab16f6bf68979e8207fe731893148a3e0ef92734241cb1140cee589"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_hidrografia_1fd5a2c2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 461170
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_hidrografia_1fd5a2c2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 73451
      sha256: "bb2a9b6d1038fd0a349135712fe131d9ac3a0001699a67351fe10caae7159b2b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hidrografia_1fd5a2c2/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hidrografia_1fd5a2c2/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hidrografia_1fd5a2c2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.171355, -16.799754, -67.661725, -16.299463]
---

# PDC Cuenca Alta del río La Paz - Hidrografía (2021)

Información geoespacial de los ríos principales, secundarios y quebradas que conforman la Cuenca Alta del Río La Paz, elaborado y digitalizado en el año 2021, en base a información proporcionada por la GAM La Paz y complementado por los otros municipios La escala de trabajo fue de 1:50.000. Este dato fue obtenido de su geoportal del Ministerio de Medio Ambiente y Agua en fecha septiembre del 2022.

## Ficha técnica

- **Capa original:** `geonode:hidrografia_1fd5a2c2`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_hidrografia_1fd5a2c2`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_hidrografia_1fd5a2c2)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 116
- **Extensión WGS84:** `[-68.171355, -16.799754, -67.661725, -16.299463]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hidrografia_1fd5a2c2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_hidrografia_1fd5a2c2) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_hidrografia_1fd5a2c2`).
[^metadata]: Metadatos de geonode:hidrografia_1fd5a2c2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hidrografia_1fd5a2c2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hidrografia_1fd5a2c2/datapackage.json`).
