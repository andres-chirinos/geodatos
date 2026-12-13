---
type: "Dataset"
title: "layer_inundacion_jwrv5"
description: "Capa vectorial infocapa:layer_inundacion_jwrv5 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_inundacion_jwrv5"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_inundacion_jwrv5)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_inundacion_jwrv5/metadata.json"
    title: "Metadatos de infocapa:layer_inundacion_jwrv5 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_inundacion_jwrv5/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_inundacion_jwrv5"
    alt_label:
      - "infocapa:layer_inundacion_jwrv5"
      - "geodatosbolivia_minplanifica_infocapa_layer_inundacion_jwrv5"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_inundacion_jwrv5/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1012193
      sha256: "7c032e608f57402b43e057e6c64f6d71f79c703d46aad804ac426701dd3450cd"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_inundacion_jwrv5/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3012185
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_inundacion_jwrv5/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 231332
      sha256: "aab56183bd0b291f22ef7bc1a9b8dcb38d28fb6cc6552b81593ce8cfb668a8a8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_inundacion_jwrv5/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_inundacion_jwrv5/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_inundacion_jwrv5/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.620036, -18.93805, -61.177402, -11.706678]
---

# layer_inundacion_jwrv5

Capa vectorial infocapa:layer_inundacion_jwrv5 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_inundacion_jwrv5`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_inundacion_jwrv5`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_inundacion_jwrv5)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 90
- **Extensión WGS84:** `[-67.620036, -18.93805, -61.177402, -11.706678]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_inundacion_jwrv5/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_inundacion_jwrv5) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_inundacion_jwrv5`).
[^metadata]: Metadatos de infocapa:layer_inundacion_jwrv5 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_inundacion_jwrv5/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_inundacion_jwrv5/datapackage.json`).
