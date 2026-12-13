---
type: "Dataset"
title: "layer_cauda_especifico_por_unidad_hidrografica_nipm"
description: "Capa vectorial infocapa:layer_cauda_especifico_por_unidad_hidrografica_nipm de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_cauda_especifico_por_unidad_hidrografica_nipm"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_cauda_especifico_por_unidad_hidrografica_nipm)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_cauda_especifico_por_unidad_hidrografica_nipm/metadata.json"
    title: "Metadatos de infocapa:layer_cauda_especifico_por_unidad_hidrografica_nipm en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_cauda_especifico_por_unidad_hidrografica_nipm/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_cauda_especifico_por_unidad_hidrografica_nipm"
    alt_label:
      - "infocapa:layer_cauda_especifico_por_unidad_hidrografica_nipm"
      - "geodatosbolivia_minplanifica_infocapa_layer_cauda_especifico_por_unidad_hidrografica_nipm"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_cauda_especifico_por_unidad_hidrografica_nipm/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 18531782
      sha256: "78bb49da4c5d05fe2090a3c3a76fcdc1e948560ff4a0d442df41217b0413949e"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_cauda_especifico_por_unidad_hidrografica_nipm/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 58439769
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_cauda_especifico_por_unidad_hidrografica_nipm/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2304104
      sha256: "3e3b94eadd9b8480355598472cba749aae8ecd6552bbda7b605d431d7c387425"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_cauda_especifico_por_unidad_hidrografica_nipm/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_cauda_especifico_por_unidad_hidrografica_nipm/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_cauda_especifico_por_unidad_hidrografica_nipm/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644412, -22.906219, -57.454433, -9.669631]
---

# layer_cauda_especifico_por_unidad_hidrografica_nipm

Capa vectorial infocapa:layer_cauda_especifico_por_unidad_hidrografica_nipm de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_cauda_especifico_por_unidad_hidrografica_nipm`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_cauda_especifico_por_unidad_hidrografica_nipm`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_cauda_especifico_por_unidad_hidrografica_nipm)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 65
- **Extensión WGS84:** `[-69.644412, -22.906219, -57.454433, -9.669631]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_cauda_especifico_por_unidad_hidrografica_nipm/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_cauda_especifico_por_unidad_hidrografica_nipm) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_cauda_especifico_por_unidad_hidrografica_nipm`).
[^metadata]: Metadatos de infocapa:layer_cauda_especifico_por_unidad_hidrografica_nipm en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_cauda_especifico_por_unidad_hidrografica_nipm/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_cauda_especifico_por_unidad_hidrografica_nipm/datapackage.json`).
