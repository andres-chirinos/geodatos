---
type: "Dataset"
title: "layer_campos_de_explotacion_petrolera_ggilf"
description: "Capa vectorial infocapa:layer_campos_de_explotacion_petrolera_ggilf de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_campos_de_explotacion_petrolera_ggilf"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_campos_de_explotacion_petrolera_ggilf)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_campos_de_explotacion_petrolera_ggilf/metadata.json"
    title: "Metadatos de infocapa:layer_campos_de_explotacion_petrolera_ggilf en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_campos_de_explotacion_petrolera_ggilf/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_campos_de_explotacion_petrolera_ggilf"
    alt_label:
      - "infocapa:layer_campos_de_explotacion_petrolera_ggilf"
      - "geodatosbolivia_minplanifica_infocapa_layer_campos_de_explotacion_petrolera_ggilf"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_campos_de_explotacion_petrolera_ggilf/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 53671
      sha256: "26db1105f4008ebf48f546dbb8f7f8d808b18c1d82fe902cbacc4e883503f51d"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_campos_de_explotacion_petrolera_ggilf/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 194647
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_campos_de_explotacion_petrolera_ggilf/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 42246
      sha256: "95ff3f7cc317305d30632be27f9bc34847c642c7138ea1853a308af5a69ecda0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_campos_de_explotacion_petrolera_ggilf/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_campos_de_explotacion_petrolera_ggilf/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_campos_de_explotacion_petrolera_ggilf/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.998317, -22.727745, -62.812228, -16.847123]
---

# layer_campos_de_explotacion_petrolera_ggilf

Capa vectorial infocapa:layer_campos_de_explotacion_petrolera_ggilf de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_campos_de_explotacion_petrolera_ggilf`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_campos_de_explotacion_petrolera_ggilf`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_campos_de_explotacion_petrolera_ggilf)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 106
- **Extensión WGS84:** `[-64.998317, -22.727745, -62.812228, -16.847123]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_campos_de_explotacion_petrolera_ggilf/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_campos_de_explotacion_petrolera_ggilf) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_campos_de_explotacion_petrolera_ggilf`).
[^metadata]: Metadatos de infocapa:layer_campos_de_explotacion_petrolera_ggilf en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_campos_de_explotacion_petrolera_ggilf/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_campos_de_explotacion_petrolera_ggilf/datapackage.json`).
