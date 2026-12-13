---
type: "Dataset"
title: "recinto"
description: "Capa vectorial social:recinto de Sistema de Catastro del Gobierno Autónomo Municipal de Cobija archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "cobija_siscat"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_cobija_siscat_social_recinto"
    title: "Ítem archivado en Archive.org (geodatosbolivia_cobija_siscat_social_recinto)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/social_recinto/metadata.json"
    title: "Metadatos de social:recinto en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/social_recinto/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "recinto"
    alt_label:
      - "social:recinto"
      - "geodatosbolivia_cobija_siscat_social_recinto"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_cobija_siscat_social_recinto/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 15372
      sha256: "bdc50880a3a7b0ded020e60bb56c18a7fc3a3f5d9f7d919f3a8048b8288dba17"
    - ref: "https://archive.org/download/geodatosbolivia_cobija_siscat_social_recinto/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 47978
    - ref: "https://archive.org/download/geodatosbolivia_cobija_siscat_social_recinto/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 28331
      sha256: "5c098788c15dcd713605ca66364359bb521cf6ffba31d24a9538b34e3985157f"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/cobija_siscat.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/social_recinto/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Catastro del Gobierno Autónomo Municipal de Cobija"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/social_recinto/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Catastro del Gobierno Autónomo Municipal de Cobija"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/social_recinto/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.56477, -12.39163, -65.320111, -10.057803]
---

# recinto

Capa vectorial social:recinto de Sistema de Catastro del Gobierno Autónomo Municipal de Cobija archivada en Archive.org.

## Ficha técnica

- **Capa original:** `social:recinto`[^metadata]
- **Fuente:** [Sistema de Catastro del Gobierno Autónomo Municipal de Cobija](../services/cobija_siscat.md)
- **Ítem Archive.org:** [`geodatosbolivia_cobija_siscat_social_recinto`](https://archive.org/details/geodatosbolivia_cobija_siscat_social_recinto)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 162
- **Extensión WGS84:** `[-69.56477, -12.39163, -65.320111, -10.057803]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/social_recinto/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_cobija_siscat_social_recinto) (`https://archive.org/details/geodatosbolivia_cobija_siscat_social_recinto`).
[^metadata]: Metadatos de social:recinto en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/social_recinto/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/social_recinto/datapackage.json`).
