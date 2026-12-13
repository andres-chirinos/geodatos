---
type: "Dataset"
title: "layer_potencial_agroproductivo_cocha_vf6mbl"
description: "Capa vectorial infocapa:layer_potencial_agroproductivo_cocha_vf6mbl de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_potencial_agroproductivo_cocha_vf6mbl"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_potencial_agroproductivo_cocha_vf6mbl)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_potencial_agroproductivo_cocha_vf6mbl/metadata.json"
    title: "Metadatos de infocapa:layer_potencial_agroproductivo_cocha_vf6mbl en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_potencial_agroproductivo_cocha_vf6mbl/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_potencial_agroproductivo_cocha_vf6mbl"
    alt_label:
      - "infocapa:layer_potencial_agroproductivo_cocha_vf6mbl"
      - "geodatosbolivia_minplanifica_infocapa_layer_potencial_agroproductivo_cocha_vf6mbl"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_potencial_agroproductivo_cocha_vf6mbl/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11483
      sha256: "7ede93521d46f9c590be82130730b349cb84db8101147c4490ac3e91726e36f7"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_potencial_agroproductivo_cocha_vf6mbl/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 32268
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_potencial_agroproductivo_cocha_vf6mbl/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 29930
      sha256: "20fcccab2d3c05d2fb581307120dcc7e8e181214273ef0165273f2d823a4e6e9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_potencial_agroproductivo_cocha_vf6mbl/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_potencial_agroproductivo_cocha_vf6mbl/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_potencial_agroproductivo_cocha_vf6mbl/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.255253, -17.429189, -66.207289, -17.349891]
---

# layer_potencial_agroproductivo_cocha_vf6mbl

Capa vectorial infocapa:layer_potencial_agroproductivo_cocha_vf6mbl de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_potencial_agroproductivo_cocha_vf6mbl`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_potencial_agroproductivo_cocha_vf6mbl`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_potencial_agroproductivo_cocha_vf6mbl)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 15
- **Extensión WGS84:** `[-66.255253, -17.429189, -66.207289, -17.349891]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_potencial_agroproductivo_cocha_vf6mbl/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_potencial_agroproductivo_cocha_vf6mbl) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_potencial_agroproductivo_cocha_vf6mbl`).
[^metadata]: Metadatos de infocapa:layer_potencial_agroproductivo_cocha_vf6mbl en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_potencial_agroproductivo_cocha_vf6mbl/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_potencial_agroproductivo_cocha_vf6mbl/datapackage.json`).
