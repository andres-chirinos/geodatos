---
type: "Dataset"
title: "Centralidades Nucleos Urbanos"
description: "Centralidades, Núcleos Urbanos, SMP."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_cnu_nucleosurbanos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_cnu_nucleosurbanos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_cnu_nucleosurbanos/metadata.json"
    title: "Metadatos de sit:cnu_nucleosurbanos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_cnu_nucleosurbanos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Centralidades Nucleos Urbanos"
    alt_label:
      - "sit:cnu_nucleosurbanos"
      - "geodatosbolivia_lapaz_sit_alt_sit_cnu_nucleosurbanos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_cnu_nucleosurbanos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 89673
      sha256: "f7087e433448afccc416006152bb2c181b116b4dc4ada8caa5d35e87a4a6da80"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_cnu_nucleosurbanos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 276511
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_cnu_nucleosurbanos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 43669
      sha256: "506d5f9e6539be09a378ae006001478c0a2803dbd54ce8e2997762f1fca7618b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_cnu_nucleosurbanos/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_cnu_nucleosurbanos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_cnu_nucleosurbanos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.168249, -16.588011, -68.044523, -16.468247]
---

# Centralidades Nucleos Urbanos

Centralidades, Núcleos Urbanos, SMP.

## Ficha técnica

- **Capa original:** `sit:cnu_nucleosurbanos`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_cnu_nucleosurbanos`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_cnu_nucleosurbanos)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 27
- **Extensión WGS84:** `[-68.168249, -16.588011, -68.044523, -16.468247]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_cnu_nucleosurbanos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_cnu_nucleosurbanos) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_cnu_nucleosurbanos`).
[^metadata]: Metadatos de sit:cnu_nucleosurbanos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_cnu_nucleosurbanos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_cnu_nucleosurbanos/datapackage.json`).
