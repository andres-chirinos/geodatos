---
type: "Dataset"
title: "puntos_publicidad"
description: "Capa vectorial publicidad:puntos_publicidad de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_ssem"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_ssem_publicidad_puntos_publicidad"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_publicidad_puntos_publicidad)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/publicidad_puntos_publicidad/metadata.json"
    title: "Metadatos de publicidad:puntos_publicidad en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/publicidad_puntos_publicidad/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "puntos_publicidad"
    alt_label:
      - "publicidad:puntos_publicidad"
      - "geodatosbolivia_lapaz_ssem_publicidad_puntos_publicidad"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_publicidad_puntos_publicidad/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 20351
      sha256: "caeeb9a8a92bc4aa4c370ccf7d3393ca8924ac2c8fe7105d398b1f7aa7ac22a0"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_publicidad_puntos_publicidad/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 109964
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_publicidad_puntos_publicidad/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 32118
      sha256: "902c722d0c2615241b68734e03a889a77af0f6f0ecaf6570a79c3efa777d60f4"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_ssem.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/publicidad_puntos_publicidad/collection.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/publicidad_puntos_publicidad/datapackage.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/publicidad_puntos_publicidad/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.147341, -16.546718, -68.069924, -16.482841]
---

# puntos_publicidad

Capa vectorial publicidad:puntos_publicidad de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `publicidad:puntos_publicidad`[^metadata]
- **Fuente:** [Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz](../services/lapaz_ssem.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_ssem_publicidad_puntos_publicidad`](https://archive.org/details/geodatosbolivia_lapaz_ssem_publicidad_puntos_publicidad)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 250
- **Extensión WGS84:** `[-68.147341, -16.546718, -68.069924, -16.482841]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/publicidad_puntos_publicidad/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_publicidad_puntos_publicidad) (`https://archive.org/details/geodatosbolivia_lapaz_ssem_publicidad_puntos_publicidad`).
[^metadata]: Metadatos de publicidad:puntos_publicidad en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/publicidad_puntos_publicidad/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/publicidad_puntos_publicidad/datapackage.json`).
