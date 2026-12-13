---
type: "Dataset"
title: "vias"
description: "Capa vectorial DEGEM:vias de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_vias"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_degem_vias)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_vias/metadata.json"
    title: "Metadatos de DEGEM:vias en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_vias/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "vias"
    alt_label:
      - "DEGEM:vias"
      - "geodatosbolivia_lapaz_ssem_degem_vias"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_vias/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2832718
      sha256: "6f6d4f6add191b6a69c02d47d8a85bec96949b15aa4e359b51777a6f6369436e"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_vias/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 15229118
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_vias/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 919891
      sha256: "4ddcb9a367ec756657a70cb2a45879e95eb181e8ec5073a3ba7492f104e9866a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_vias/collection.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_vias/datapackage.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_vias/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.242745, -16.608227, -67.727811, -15.862958]
---

# vias

Capa vectorial DEGEM:vias de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `DEGEM:vias`[^metadata]
- **Fuente:** [Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz](../services/lapaz_ssem.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_ssem_degem_vias`](https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_vias)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:404000`
- **Número de entidades:** 25951
- **Extensión WGS84:** `[-68.242745, -16.608227, -67.727811, -15.862958]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_vias/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_degem_vias) (`https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_vias`).
[^metadata]: Metadatos de DEGEM:vias en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_vias/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_vias/datapackage.json`).
