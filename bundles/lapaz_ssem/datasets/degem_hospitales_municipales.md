---
type: "Dataset"
title: "hospitales_municipales"
description: "Capa vectorial DEGEM:hospitales_municipales de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_hospitales_municipales"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_degem_hospitales_municipales)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_hospitales_municipales/metadata.json"
    title: "Metadatos de DEGEM:hospitales_municipales en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_hospitales_municipales/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "hospitales_municipales"
    alt_label:
      - "DEGEM:hospitales_municipales"
      - "geodatosbolivia_lapaz_ssem_degem_hospitales_municipales"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_hospitales_municipales/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2354
      sha256: "7c006db6442f17cf46dd81bf610b91ab846c20a71599d9afc3874423779cb0b5"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_hospitales_municipales/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1745
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_hospitales_municipales/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17941
      sha256: "95c8e23111b945299384f11236f7c7af1ff90f942895e9c304c4181b458ce4a2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_hospitales_municipales/collection.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_hospitales_municipales/datapackage.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_hospitales_municipales/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.165821, -16.542473, -68.071905, -16.471075]
---

# hospitales_municipales

Capa vectorial DEGEM:hospitales_municipales de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `DEGEM:hospitales_municipales`[^metadata]
- **Fuente:** [Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz](../services/lapaz_ssem.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_ssem_degem_hospitales_municipales`](https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_hospitales_municipales)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5
- **Extensión WGS84:** `[-68.165821, -16.542473, -68.071905, -16.471075]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_hospitales_municipales/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_degem_hospitales_municipales) (`https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_hospitales_municipales`).
[^metadata]: Metadatos de DEGEM:hospitales_municipales en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_hospitales_municipales/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_hospitales_municipales/datapackage.json`).
