---
type: "Dataset"
title: "layer_areas_urbanas_homologad_u0y2ag"
description: "Capa vectorial infocapa:layer_areas_urbanas_homologad_u0y2ag de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_areas_urbanas_homologad_u0y2ag"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_areas_urbanas_homologad_u0y2ag)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_areas_urbanas_homologad_u0y2ag/metadata.json"
    title: "Metadatos de infocapa:layer_areas_urbanas_homologad_u0y2ag en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_areas_urbanas_homologad_u0y2ag/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_areas_urbanas_homologad_u0y2ag"
    alt_label:
      - "infocapa:layer_areas_urbanas_homologad_u0y2ag"
      - "geodatosbolivia_minplanifica_infocapa_layer_areas_urbanas_homologad_u0y2ag"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_areas_urbanas_homologad_u0y2ag/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 28523
      sha256: "3363eb5c2ca1de1ebcf4c983775ad29eaa47a0d4bef9a7e679e171b51b4e76f8"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_areas_urbanas_homologad_u0y2ag/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 108878
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_areas_urbanas_homologad_u0y2ag/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 44470
      sha256: "01d282cf02cb7e485dcd3d3c7852d7768d32803334a3383ecdacb650f94811a6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_areas_urbanas_homologad_u0y2ag/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_areas_urbanas_homologad_u0y2ag/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_areas_urbanas_homologad_u0y2ag/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.544551, -20.070113, -63.502153, -19.991354]
---

# layer_areas_urbanas_homologad_u0y2ag

Capa vectorial infocapa:layer_areas_urbanas_homologad_u0y2ag de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_areas_urbanas_homologad_u0y2ag`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_areas_urbanas_homologad_u0y2ag`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_areas_urbanas_homologad_u0y2ag)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 59
- **Extensión WGS84:** `[-63.544551, -20.070113, -63.502153, -19.991354]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_areas_urbanas_homologad_u0y2ag/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_areas_urbanas_homologad_u0y2ag) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_areas_urbanas_homologad_u0y2ag`).
[^metadata]: Metadatos de infocapa:layer_areas_urbanas_homologad_u0y2ag en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_areas_urbanas_homologad_u0y2ag/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_areas_urbanas_homologad_u0y2ag/datapackage.json`).
