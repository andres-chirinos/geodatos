---
type: "Dataset"
title: "layer_erosion_bcr51"
description: "Capa vectorial infocapa:layer_erosion_bcr51 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_erosion_bcr51"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_erosion_bcr51)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_erosion_bcr51/metadata.json"
    title: "Metadatos de infocapa:layer_erosion_bcr51 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_erosion_bcr51/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_erosion_bcr51"
    alt_label:
      - "infocapa:layer_erosion_bcr51"
      - "geodatosbolivia_minplanifica_infocapa_layer_erosion_bcr51"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_erosion_bcr51/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4999583
      sha256: "4141007215249a603abcd9daa9deababaa5d251c76657e1b3822c7131d97179c"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_erosion_bcr51/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 17734380
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_erosion_bcr51/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1095683
      sha256: "68ad6c85e9801e825d5b79746e29e414e48cec53b097bbc757656fcf806a3d3c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_erosion_bcr51/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_erosion_bcr51/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_erosion_bcr51/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-70.040303, -22.917976, -57.697821, -14.759148]
---

# layer_erosion_bcr51

Capa vectorial infocapa:layer_erosion_bcr51 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_erosion_bcr51`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_erosion_bcr51`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_erosion_bcr51)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1081
- **Extensión WGS84:** `[-70.040303, -22.917976, -57.697821, -14.759148]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_erosion_bcr51/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_erosion_bcr51) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_erosion_bcr51`).
[^metadata]: Metadatos de infocapa:layer_erosion_bcr51 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_erosion_bcr51/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_erosion_bcr51/datapackage.json`).
