---
type: "Dataset"
title: "layer_vias_secundarias_tqtckf"
description: "Capa vectorial infocapa:layer_vias_secundarias_tqtckf de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_vias_secundarias_tqtckf"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_vias_secundarias_tqtckf)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_vias_secundarias_tqtckf/metadata.json"
    title: "Metadatos de infocapa:layer_vias_secundarias_tqtckf en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_vias_secundarias_tqtckf/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_vias_secundarias_tqtckf"
    alt_label:
      - "infocapa:layer_vias_secundarias_tqtckf"
      - "geodatosbolivia_minplanifica_infocapa_layer_vias_secundarias_tqtckf"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_vias_secundarias_tqtckf/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 12456256
      sha256: "3e85e553fce6e3a49b674adfc2264413a3a548f60d50599de6495325fa3b4bf0"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_vias_secundarias_tqtckf/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 41296758
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_vias_secundarias_tqtckf/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 3758943
      sha256: "c47807aa5b12716cfc9af7114b8d5a1cf00613ed12122982f72f56ab1c17f7cd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_vias_secundarias_tqtckf/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_vias_secundarias_tqtckf/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_vias_secundarias_tqtckf/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.616746, -22.880832, -57.484357, -10.058502]
---

# layer_vias_secundarias_tqtckf

Capa vectorial infocapa:layer_vias_secundarias_tqtckf de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_vias_secundarias_tqtckf`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_vias_secundarias_tqtckf`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_vias_secundarias_tqtckf)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5516
- **Extensión WGS84:** `[-69.616746, -22.880832, -57.484357, -10.058502]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_vias_secundarias_tqtckf/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_vias_secundarias_tqtckf) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_vias_secundarias_tqtckf`).
[^metadata]: Metadatos de infocapa:layer_vias_secundarias_tqtckf en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_vias_secundarias_tqtckf/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_vias_secundarias_tqtckf/datapackage.json`).
