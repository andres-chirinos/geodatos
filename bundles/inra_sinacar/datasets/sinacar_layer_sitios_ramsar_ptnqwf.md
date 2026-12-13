---
type: "Dataset"
title: "layer_sitios_ramsar_ptnqwf"
description: "Capa vectorial sinacar:layer_sitios_ramsar_ptnqwf de Sistema Nacional de Catastro Rural Ambiental (SINACAR) del Instituto Nacional de Reforma Agraria (INRA) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "inra_sinacar"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_inra_sinacar_sinacar_layer_sitios_ramsar_ptnqwf"
    title: "Ítem archivado en Archive.org (geodatosbolivia_inra_sinacar_sinacar_layer_sitios_ramsar_ptnqwf)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_sitios_ramsar_ptnqwf/metadata.json"
    title: "Metadatos de sinacar:layer_sitios_ramsar_ptnqwf en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_sitios_ramsar_ptnqwf/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_sitios_ramsar_ptnqwf"
    alt_label:
      - "sinacar:layer_sitios_ramsar_ptnqwf"
      - "geodatosbolivia_inra_sinacar_sinacar_layer_sitios_ramsar_ptnqwf"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_inra_sinacar_sinacar_layer_sitios_ramsar_ptnqwf/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1214537
      sha256: "4422c8771d5d1a036018b95457eb3fc7d5db4013fcbd7218ee6d0ef32513b1bc"
    - ref: "https://archive.org/download/geodatosbolivia_inra_sinacar_sinacar_layer_sitios_ramsar_ptnqwf/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3670518
    - ref: "https://archive.org/download/geodatosbolivia_inra_sinacar_sinacar_layer_sitios_ramsar_ptnqwf/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 159046
      sha256: "d4e882ad6d00e9966dd212c564aa836523245eda13dbd96952812d92239cc642"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/inra_sinacar.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_sitios_ramsar_ptnqwf/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Nacional de Catastro Rural Ambiental (SINACAR) del Instituto Nacional de Reforma Agraria (INRA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_sitios_ramsar_ptnqwf/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Nacional de Catastro Rural Ambiental (SINACAR) del Instituto Nacional de Reforma Agraria (INRA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_sitios_ramsar_ptnqwf/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.413406, -22.897144, -57.454434, -10.466793]
---

# layer_sitios_ramsar_ptnqwf

Capa vectorial sinacar:layer_sitios_ramsar_ptnqwf de Sistema Nacional de Catastro Rural Ambiental (SINACAR) del Instituto Nacional de Reforma Agraria (INRA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sinacar:layer_sitios_ramsar_ptnqwf`[^metadata]
- **Fuente:** [Sistema Nacional de Catastro Rural Ambiental (SINACAR) del Instituto Nacional de Reforma Agraria (INRA)](../services/inra_sinacar.md)
- **Ítem Archive.org:** [`geodatosbolivia_inra_sinacar_sinacar_layer_sitios_ramsar_ptnqwf`](https://archive.org/details/geodatosbolivia_inra_sinacar_sinacar_layer_sitios_ramsar_ptnqwf)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 105
- **Extensión WGS84:** `[-69.413406, -22.897144, -57.454434, -10.466793]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_sitios_ramsar_ptnqwf/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_inra_sinacar_sinacar_layer_sitios_ramsar_ptnqwf) (`https://archive.org/details/geodatosbolivia_inra_sinacar_sinacar_layer_sitios_ramsar_ptnqwf`).
[^metadata]: Metadatos de sinacar:layer_sitios_ramsar_ptnqwf en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_sitios_ramsar_ptnqwf/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_sitios_ramsar_ptnqwf/datapackage.json`).
