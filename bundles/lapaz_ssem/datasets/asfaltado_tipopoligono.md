---
type: "Dataset"
title: "tipopoligono"
description: "Capa vectorial asfaltado:tipopoligono de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_ssem_asfaltado_tipopoligono"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_asfaltado_tipopoligono)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/asfaltado_tipopoligono/metadata.json"
    title: "Metadatos de asfaltado:tipopoligono en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/asfaltado_tipopoligono/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "tipopoligono"
    alt_label:
      - "asfaltado:tipopoligono"
      - "geodatosbolivia_lapaz_ssem_asfaltado_tipopoligono"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_asfaltado_tipopoligono/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4344
      sha256: "c187c2e1804901752f350758545678881923a4421bf7b5137c1986a331c7169a"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_asfaltado_tipopoligono/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5812
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_asfaltado_tipopoligono/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18874
      sha256: "9b88b66506a387409e8699b84d4a89ecf65db70c674fa565b2f474b41d44f66b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/asfaltado_tipopoligono/collection.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/asfaltado_tipopoligono/datapackage.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/asfaltado_tipopoligono/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.139638, -16.496618, -68.127879, -16.488917]
---

# tipopoligono

Capa vectorial asfaltado:tipopoligono de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `asfaltado:tipopoligono`[^metadata]
- **Fuente:** [Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz](../services/lapaz_ssem.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_ssem_asfaltado_tipopoligono`](https://archive.org/details/geodatosbolivia_lapaz_ssem_asfaltado_tipopoligono)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 10
- **Extensión WGS84:** `[-68.139638, -16.496618, -68.127879, -16.488917]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/asfaltado_tipopoligono/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_asfaltado_tipopoligono) (`https://archive.org/details/geodatosbolivia_lapaz_ssem_asfaltado_tipopoligono`).
[^metadata]: Metadatos de asfaltado:tipopoligono en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/asfaltado_tipopoligono/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/asfaltado_tipopoligono/datapackage.json`).
