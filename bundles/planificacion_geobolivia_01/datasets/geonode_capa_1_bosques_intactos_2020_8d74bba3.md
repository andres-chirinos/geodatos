---
type: "Dataset"
title: "Bosques Intactos - gestión (2020)"
description: "Cobertura de distribución espacial de bosques que no han sido fragmentados y mantienen su integridad natural y por lo tanto sus funciones. Obtenido de Global Forest Watch 2020."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_capa_1_bosques_intactos_2020_8d74bba3"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_capa_1_bosques_intactos_2020_8d74bba3)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_capa_1_bosques_intactos_2020_8d74bba3/metadata.json"
    title: "Metadatos de geonode:capa_1_bosques_intactos_2020_8d74bba3 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_capa_1_bosques_intactos_2020_8d74bba3/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Bosques Intactos - gestión (2020)"
    alt_label:
      - "geonode:capa_1_bosques_intactos_2020_8d74bba3"
      - "geodatosbolivia_planificacion_geobolivia_geonode_capa_1_bosques_intactos_2020_8d74bba3"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_capa_1_bosques_intactos_2020_8d74bba3/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4423061
      sha256: "4ee138db511a02c2aad59aa6b2e3b80c115ff9f2c3f450b5fc94becffe40d180"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_capa_1_bosques_intactos_2020_8d74bba3/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 12703709
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_capa_1_bosques_intactos_2020_8d74bba3/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 502675
      sha256: "bdbd2acf9ba791cb30f7c0575bbe91c173b395e5764e723c4e3207259e571083"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_capa_1_bosques_intactos_2020_8d74bba3/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_capa_1_bosques_intactos_2020_8d74bba3/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_capa_1_bosques_intactos_2020_8d74bba3/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.083687, -22.59031, -57.568949, -9.69759]
---

# Bosques Intactos - gestión (2020)

Cobertura de distribución espacial de bosques que no han sido fragmentados y mantienen su integridad natural y por lo tanto sus funciones. Obtenido de Global Forest Watch 2020.

## Ficha técnica

- **Capa original:** `geonode:capa_1_bosques_intactos_2020_8d74bba3`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_capa_1_bosques_intactos_2020_8d74bba3`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_capa_1_bosques_intactos_2020_8d74bba3)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-69.083687, -22.59031, -57.568949, -9.69759]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_capa_1_bosques_intactos_2020_8d74bba3/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_capa_1_bosques_intactos_2020_8d74bba3) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_capa_1_bosques_intactos_2020_8d74bba3`).
[^metadata]: Metadatos de geonode:capa_1_bosques_intactos_2020_8d74bba3 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_capa_1_bosques_intactos_2020_8d74bba3/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_capa_1_bosques_intactos_2020_8d74bba3/datapackage.json`).
