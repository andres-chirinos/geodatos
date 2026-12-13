---
type: "Dataset"
title: "layer_prueba_corredor_fluvial_sudamerica_co7om"
description: "Capa vectorial infocapa:layer_prueba_corredor_fluvial_sudamerica_co7om de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_prueba_corredor_fluvial_sudamerica_co7om"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_prueba_corredor_fluvial_sudamerica_co7om)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_prueba_corredor_fluvial_sudamerica_co7om/metadata.json"
    title: "Metadatos de infocapa:layer_prueba_corredor_fluvial_sudamerica_co7om en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_prueba_corredor_fluvial_sudamerica_co7om/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_prueba_corredor_fluvial_sudamerica_co7om"
    alt_label:
      - "infocapa:layer_prueba_corredor_fluvial_sudamerica_co7om"
      - "geodatosbolivia_minplanifica_infocapa_layer_prueba_corredor_fluvial_sudamerica_co7om"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_prueba_corredor_fluvial_sudamerica_co7om/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 20971
      sha256: "53e6b8cf26967607ba595554bd56538cd7fdcad805c971a36d98fd01a88bd40c"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_prueba_corredor_fluvial_sudamerica_co7om/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 36906
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_prueba_corredor_fluvial_sudamerica_co7om/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 27271
      sha256: "30a8974a0568370e49230c12d0e0d42c4615b1d5089698292a07b482aad3322e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_prueba_corredor_fluvial_sudamerica_co7om/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_prueba_corredor_fluvial_sudamerica_co7om/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_prueba_corredor_fluvial_sudamerica_co7om/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-60.772224, -33.951998, -57.150859, -18.952459]
---

# layer_prueba_corredor_fluvial_sudamerica_co7om

Capa vectorial infocapa:layer_prueba_corredor_fluvial_sudamerica_co7om de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_prueba_corredor_fluvial_sudamerica_co7om`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_prueba_corredor_fluvial_sudamerica_co7om`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_prueba_corredor_fluvial_sudamerica_co7om)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-60.772224, -33.951998, -57.150859, -18.952459]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_prueba_corredor_fluvial_sudamerica_co7om/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_prueba_corredor_fluvial_sudamerica_co7om) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_prueba_corredor_fluvial_sudamerica_co7om`).
[^metadata]: Metadatos de infocapa:layer_prueba_corredor_fluvial_sudamerica_co7om en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_prueba_corredor_fluvial_sudamerica_co7om/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_prueba_corredor_fluvial_sudamerica_co7om/datapackage.json`).
