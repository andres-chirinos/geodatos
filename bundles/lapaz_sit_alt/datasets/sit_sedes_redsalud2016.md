---
type: "Dataset"
title: "Red de Salud 2016"
description: "Red de Salud del departamento de La Paz, fuente SEDES"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit_alt"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_sedes_redsalud2016"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_sedes_redsalud2016)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_sedes_redsalud2016/metadata.json"
    title: "Metadatos de sit:sedes_redsalud2016 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_sedes_redsalud2016/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red de Salud 2016"
    alt_label:
      - "sit:sedes_redsalud2016"
      - "geodatosbolivia_lapaz_sit_alt_sit_sedes_redsalud2016"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_sedes_redsalud2016/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 478415
      sha256: "f4f691b3a86d5b48aea14c70a0a3229b95c833f8cad72564f3c92fb73718060f"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_sedes_redsalud2016/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1597699
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_sedes_redsalud2016/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 122536
      sha256: "c57ba893047c51fd1d79f525d3731f70a137a17180de5c4be8e162d37caf8b2d"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit_alt.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_sedes_redsalud2016/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_sedes_redsalud2016/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_sedes_redsalud2016/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.64573, -18.053536, -66.732901, -11.857232]
---

# Red de Salud 2016

Red de Salud del departamento de La Paz, fuente SEDES

## Ficha técnica

- **Capa original:** `sit:sedes_redsalud2016`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_sedes_redsalud2016`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_sedes_redsalud2016)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 27
- **Extensión WGS84:** `[-69.64573, -18.053536, -66.732901, -11.857232]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_sedes_redsalud2016/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_sedes_redsalud2016) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_sedes_redsalud2016`).
[^metadata]: Metadatos de sit:sedes_redsalud2016 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_sedes_redsalud2016/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_sedes_redsalud2016/datapackage.json`).
