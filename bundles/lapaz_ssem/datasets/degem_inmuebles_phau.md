---
type: "Dataset"
title: "inmuebles_phau"
description: "Capa vectorial DEGEM:inmuebles_phau de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_inmuebles_phau"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_degem_inmuebles_phau)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_inmuebles_phau/metadata.json"
    title: "Metadatos de DEGEM:inmuebles_phau en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_inmuebles_phau/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "inmuebles_phau"
    alt_label:
      - "DEGEM:inmuebles_phau"
      - "geodatosbolivia_lapaz_ssem_degem_inmuebles_phau"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_inmuebles_phau/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 144202
      sha256: "5a44e8c4ab94cc8dd76b2c7999b3c7224aa4e0a4976d3c30f387eef4d30cce35"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_inmuebles_phau/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 732464
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_inmuebles_phau/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 73654
      sha256: "39f6a8d854424427173043b3772040e20095f73204cb95b50f284dc60e690145"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_inmuebles_phau/collection.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_inmuebles_phau/datapackage.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_inmuebles_phau/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.145703, -16.541081, -68.086082, -16.488289]
---

# inmuebles_phau

Capa vectorial DEGEM:inmuebles_phau de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `DEGEM:inmuebles_phau`[^metadata]
- **Fuente:** [Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz](../services/lapaz_ssem.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_ssem_degem_inmuebles_phau`](https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_inmuebles_phau)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1101
- **Extensión WGS84:** `[-68.145703, -16.541081, -68.086082, -16.488289]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_inmuebles_phau/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_degem_inmuebles_phau) (`https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_inmuebles_phau`).
[^metadata]: Metadatos de DEGEM:inmuebles_phau en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_inmuebles_phau/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_inmuebles_phau/datapackage.json`).
