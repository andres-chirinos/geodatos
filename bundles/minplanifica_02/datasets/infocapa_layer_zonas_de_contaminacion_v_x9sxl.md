---
type: "Dataset"
title: "layer_zonas_de_contaminacion_v_x9sxl"
description: "Capa vectorial infocapa:layer_zonas_de_contaminacion_v_x9sxl de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_zonas_de_contaminacion_v_x9sxl"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_zonas_de_contaminacion_v_x9sxl)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_zonas_de_contaminacion_v_x9sxl/metadata.json"
    title: "Metadatos de infocapa:layer_zonas_de_contaminacion_v_x9sxl en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_zonas_de_contaminacion_v_x9sxl/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_zonas_de_contaminacion_v_x9sxl"
    alt_label:
      - "infocapa:layer_zonas_de_contaminacion_v_x9sxl"
      - "geodatosbolivia_minplanifica_infocapa_layer_zonas_de_contaminacion_v_x9sxl"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_zonas_de_contaminacion_v_x9sxl/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4173
      sha256: "5e409d41659c3e024c6033a73d4bd2675ac9c69d4563de823b1769e6e4d8bc92"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_zonas_de_contaminacion_v_x9sxl/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3535
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_zonas_de_contaminacion_v_x9sxl/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18700
      sha256: "742749aba5f666c22f5573f34b20bd14f84d46fa4a85b029a6e63a4213af1b20"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_zonas_de_contaminacion_v_x9sxl/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_zonas_de_contaminacion_v_x9sxl/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_zonas_de_contaminacion_v_x9sxl/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.279003, -17.384094, -63.230243, -17.270108]
---

# layer_zonas_de_contaminacion_v_x9sxl

Capa vectorial infocapa:layer_zonas_de_contaminacion_v_x9sxl de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_zonas_de_contaminacion_v_x9sxl`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_zonas_de_contaminacion_v_x9sxl`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_zonas_de_contaminacion_v_x9sxl)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-63.279003, -17.384094, -63.230243, -17.270108]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_zonas_de_contaminacion_v_x9sxl/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_zonas_de_contaminacion_v_x9sxl) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_zonas_de_contaminacion_v_x9sxl`).
[^metadata]: Metadatos de infocapa:layer_zonas_de_contaminacion_v_x9sxl en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_zonas_de_contaminacion_v_x9sxl/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_zonas_de_contaminacion_v_x9sxl/datapackage.json`).
