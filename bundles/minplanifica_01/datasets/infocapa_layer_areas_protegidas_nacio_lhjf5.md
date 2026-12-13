---
type: "Dataset"
title: "layer_areas_protegidas_nacio_lhjf5"
description: "Capa vectorial infocapa:layer_areas_protegidas_nacio_lhjf5 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_areas_protegidas_nacio_lhjf5"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_areas_protegidas_nacio_lhjf5)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_areas_protegidas_nacio_lhjf5/metadata.json"
    title: "Metadatos de infocapa:layer_areas_protegidas_nacio_lhjf5 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_areas_protegidas_nacio_lhjf5/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_areas_protegidas_nacio_lhjf5"
    alt_label:
      - "infocapa:layer_areas_protegidas_nacio_lhjf5"
      - "geodatosbolivia_minplanifica_infocapa_layer_areas_protegidas_nacio_lhjf5"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_areas_protegidas_nacio_lhjf5/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1581150
      sha256: "7fefa01a1fcd54bea29e210a690335f045d30b9537e051ced7c0b2a04dda2b4c"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_areas_protegidas_nacio_lhjf5/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4104140
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_areas_protegidas_nacio_lhjf5/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 124312
      sha256: "34f33c1fed902bcec9c7585e33a0a4453162bd330a71f1877e1c66eb58ee97e5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_areas_protegidas_nacio_lhjf5/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_areas_protegidas_nacio_lhjf5/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_areas_protegidas_nacio_lhjf5/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.361466, -22.904341, -57.454202, -11.278329]
---

# layer_areas_protegidas_nacio_lhjf5

Capa vectorial infocapa:layer_areas_protegidas_nacio_lhjf5 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_areas_protegidas_nacio_lhjf5`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_areas_protegidas_nacio_lhjf5`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_areas_protegidas_nacio_lhjf5)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 30
- **Extensión WGS84:** `[-69.361466, -22.904341, -57.454202, -11.278329]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_areas_protegidas_nacio_lhjf5/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_areas_protegidas_nacio_lhjf5) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_areas_protegidas_nacio_lhjf5`).
[^metadata]: Metadatos de infocapa:layer_areas_protegidas_nacio_lhjf5 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_areas_protegidas_nacio_lhjf5/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_areas_protegidas_nacio_lhjf5/datapackage.json`).
