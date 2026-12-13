---
type: "Dataset"
title: "layer_produccion_agricola_y_ganade_mvmn7"
description: "Capa vectorial infocapa:layer_produccion_agricola_y_ganade_mvmn7 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_produccion_agricola_y_ganade_mvmn7"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_produccion_agricola_y_ganade_mvmn7)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_produccion_agricola_y_ganade_mvmn7/metadata.json"
    title: "Metadatos de infocapa:layer_produccion_agricola_y_ganade_mvmn7 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_produccion_agricola_y_ganade_mvmn7/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_produccion_agricola_y_ganade_mvmn7"
    alt_label:
      - "infocapa:layer_produccion_agricola_y_ganade_mvmn7"
      - "geodatosbolivia_minplanifica_infocapa_layer_produccion_agricola_y_ganade_mvmn7"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_produccion_agricola_y_ganade_mvmn7/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 27673
      sha256: "a221aea1459fd6f5f4cc9d7693a0a8a1347b4f974c6073d12c835d27a87c4fca"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_produccion_agricola_y_ganade_mvmn7/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 69074
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_produccion_agricola_y_ganade_mvmn7/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 56659
      sha256: "254d813dbb2c3dcdf8d09d921f396d4ca75d7e7cc5ae63ee2d5f92ebad3f8245"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_produccion_agricola_y_ganade_mvmn7/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_produccion_agricola_y_ganade_mvmn7/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_produccion_agricola_y_ganade_mvmn7/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.329174, -17.421043, -63.128178, -17.254699]
---

# layer_produccion_agricola_y_ganade_mvmn7

Capa vectorial infocapa:layer_produccion_agricola_y_ganade_mvmn7 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_produccion_agricola_y_ganade_mvmn7`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_produccion_agricola_y_ganade_mvmn7`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_produccion_agricola_y_ganade_mvmn7)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5
- **Extensión WGS84:** `[-63.329174, -17.421043, -63.128178, -17.254699]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_produccion_agricola_y_ganade_mvmn7/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_produccion_agricola_y_ganade_mvmn7) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_produccion_agricola_y_ganade_mvmn7`).
[^metadata]: Metadatos de infocapa:layer_produccion_agricola_y_ganade_mvmn7 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_produccion_agricola_y_ganade_mvmn7/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_produccion_agricola_y_ganade_mvmn7/datapackage.json`).
