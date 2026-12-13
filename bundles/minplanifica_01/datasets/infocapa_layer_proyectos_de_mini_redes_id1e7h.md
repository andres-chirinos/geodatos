---
type: "Dataset"
title: "layer_proyectos_de_mini_redes_id1e7h"
description: "Capa vectorial infocapa:layer_proyectos_de_mini_redes_id1e7h de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_proyectos_de_mini_redes_id1e7h"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_proyectos_de_mini_redes_id1e7h)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_proyectos_de_mini_redes_id1e7h/metadata.json"
    title: "Metadatos de infocapa:layer_proyectos_de_mini_redes_id1e7h en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_proyectos_de_mini_redes_id1e7h/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_proyectos_de_mini_redes_id1e7h"
    alt_label:
      - "infocapa:layer_proyectos_de_mini_redes_id1e7h"
      - "geodatosbolivia_minplanifica_infocapa_layer_proyectos_de_mini_redes_id1e7h"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_proyectos_de_mini_redes_id1e7h/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8102
      sha256: "ba0c5d820ab9cde3f8fe8775860547e530176580c502c200bb214e73ed61780e"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_proyectos_de_mini_redes_id1e7h/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 17734
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_proyectos_de_mini_redes_id1e7h/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 29943
      sha256: "32730e565c87c9e8adfd9364f05649a29a05f5f5116ca473e91d9fb941f6d7bf"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_proyectos_de_mini_redes_id1e7h/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_proyectos_de_mini_redes_id1e7h/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_proyectos_de_mini_redes_id1e7h/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.0684, -21.9689, -58.8067, -10.0586]
---

# layer_proyectos_de_mini_redes_id1e7h

Capa vectorial infocapa:layer_proyectos_de_mini_redes_id1e7h de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_proyectos_de_mini_redes_id1e7h`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_proyectos_de_mini_redes_id1e7h`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_proyectos_de_mini_redes_id1e7h)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 36
- **Extensión WGS84:** `[-68.0684, -21.9689, -58.8067, -10.0586]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_proyectos_de_mini_redes_id1e7h/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_proyectos_de_mini_redes_id1e7h) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_proyectos_de_mini_redes_id1e7h`).
[^metadata]: Metadatos de infocapa:layer_proyectos_de_mini_redes_id1e7h en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_proyectos_de_mini_redes_id1e7h/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_proyectos_de_mini_redes_id1e7h/datapackage.json`).
