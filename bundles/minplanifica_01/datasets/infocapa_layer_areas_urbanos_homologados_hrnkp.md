---
type: "Dataset"
title: "layer_areas_urbanos_homologados_hrnkp"
description: "Capa vectorial infocapa:layer_areas_urbanos_homologados_hrnkp de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "minplanifica"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_areas_urbanos_homologados_hrnkp"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_areas_urbanos_homologados_hrnkp)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_areas_urbanos_homologados_hrnkp/metadata.json"
    title: "Metadatos de infocapa:layer_areas_urbanos_homologados_hrnkp en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_areas_urbanos_homologados_hrnkp/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_areas_urbanos_homologados_hrnkp"
    alt_label:
      - "infocapa:layer_areas_urbanos_homologados_hrnkp"
      - "geodatosbolivia_minplanifica_infocapa_layer_areas_urbanos_homologados_hrnkp"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_areas_urbanos_homologados_hrnkp/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 581801
      sha256: "6282da0e2a09a8eadfc0d347bd35ee98992a009fcdb08035d00134437370caa4"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_areas_urbanos_homologados_hrnkp/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1225853
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_areas_urbanos_homologados_hrnkp/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 70343
      sha256: "2fdf466c40423d7d8e931dece88064e909cbb7cfcf50435a2d8fe28b7ff704ce"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/minplanifica.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_areas_urbanos_homologados_hrnkp/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_areas_urbanos_homologados_hrnkp/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_areas_urbanos_homologados_hrnkp/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.014098, -22.780479, -57.696845, -10.199783]
---

# layer_areas_urbanos_homologados_hrnkp

Capa vectorial infocapa:layer_areas_urbanos_homologados_hrnkp de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_areas_urbanos_homologados_hrnkp`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_areas_urbanos_homologados_hrnkp`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_areas_urbanos_homologados_hrnkp)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 296
- **Extensión WGS84:** `[-66.014098, -22.780479, -57.696845, -10.199783]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_areas_urbanos_homologados_hrnkp/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_areas_urbanos_homologados_hrnkp) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_areas_urbanos_homologados_hrnkp`).
[^metadata]: Metadatos de infocapa:layer_areas_urbanos_homologados_hrnkp en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_areas_urbanos_homologados_hrnkp/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_areas_urbanos_homologados_hrnkp/datapackage.json`).
