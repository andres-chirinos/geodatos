---
type: "Dataset"
title: "layer_dfghjkl_uv66g"
description: "Capa vectorial infocapa:layer_dfghjkl_uv66g de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_dfghjkl_uv66g"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_dfghjkl_uv66g)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_dfghjkl_uv66g/metadata.json"
    title: "Metadatos de infocapa:layer_dfghjkl_uv66g en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_dfghjkl_uv66g/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_dfghjkl_uv66g"
    alt_label:
      - "infocapa:layer_dfghjkl_uv66g"
      - "geodatosbolivia_minplanifica_infocapa_layer_dfghjkl_uv66g"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_dfghjkl_uv66g/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1204291
      sha256: "d11213263173dffded1f5f79c02a0edde4932991b90d7814efd1736e1ee02102"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_dfghjkl_uv66g/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7104899
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_dfghjkl_uv66g/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 329055
      sha256: "521a626bf3d0972215cb022eafefb216676c02210751d3c7297c5c1049f650a0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_dfghjkl_uv66g/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_dfghjkl_uv66g/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_dfghjkl_uv66g/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.555676, -22.851619, -57.564322, -9.834184]
---

# layer_dfghjkl_uv66g

Capa vectorial infocapa:layer_dfghjkl_uv66g de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_dfghjkl_uv66g`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_dfghjkl_uv66g`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_dfghjkl_uv66g)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 19419
- **Extensión WGS84:** `[-69.555676, -22.851619, -57.564322, -9.834184]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_dfghjkl_uv66g/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_dfghjkl_uv66g) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_dfghjkl_uv66g`).
[^metadata]: Metadatos de infocapa:layer_dfghjkl_uv66g en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_dfghjkl_uv66g/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_dfghjkl_uv66g/datapackage.json`).
