---
type: "Dataset"
title: "avanceasf"
description: "Capa vectorial asfaltado:avanceasf de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_ssem_asfaltado_avanceasf"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_asfaltado_avanceasf)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/asfaltado_avanceasf/metadata.json"
    title: "Metadatos de asfaltado:avanceasf en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/asfaltado_avanceasf/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "avanceasf"
    alt_label:
      - "asfaltado:avanceasf"
      - "geodatosbolivia_lapaz_ssem_asfaltado_avanceasf"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_asfaltado_avanceasf/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4099
      sha256: "e1f7686a0d633c792cb22c4c20e5474cc35a324029e1fa3a317ce278e606e38a"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_asfaltado_avanceasf/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4198
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_asfaltado_avanceasf/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18229
      sha256: "0648f94e38ae68f27517774136e5621b76ad54a0b1254d988130d0ded10b659b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/asfaltado_avanceasf/collection.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/asfaltado_avanceasf/datapackage.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/asfaltado_avanceasf/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.140142, -16.49657, -68.122125, -16.482493]
---

# avanceasf

Capa vectorial asfaltado:avanceasf de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `asfaltado:avanceasf`[^metadata]
- **Fuente:** [Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz](../services/lapaz_ssem.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_ssem_asfaltado_avanceasf`](https://archive.org/details/geodatosbolivia_lapaz_ssem_asfaltado_avanceasf)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-68.140142, -16.49657, -68.122125, -16.482493]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/asfaltado_avanceasf/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_asfaltado_avanceasf) (`https://archive.org/details/geodatosbolivia_lapaz_ssem_asfaltado_avanceasf`).
[^metadata]: Metadatos de asfaltado:avanceasf en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/asfaltado_avanceasf/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/asfaltado_avanceasf/datapackage.json`).
