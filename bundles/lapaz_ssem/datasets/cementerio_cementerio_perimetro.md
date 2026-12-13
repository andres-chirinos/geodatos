---
type: "Dataset"
title: "cementerio_perimetro"
description: "Capa vectorial cementerio:cementerio_perimetro de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_ssem_cementerio_cementerio_perimetro"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_cementerio_cementerio_perimetro)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/cementerio_cementerio_perimetro/metadata.json"
    title: "Metadatos de cementerio:cementerio_perimetro en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/cementerio_cementerio_perimetro/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "cementerio_perimetro"
    alt_label:
      - "cementerio:cementerio_perimetro"
      - "geodatosbolivia_lapaz_ssem_cementerio_cementerio_perimetro"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_cementerio_cementerio_perimetro/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4030
      sha256: "d105f644d3d772d1ba60842f1ec2e0b893a5598ed652fba03948940a6dde5a9d"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_cementerio_cementerio_perimetro/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1851
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_cementerio_cementerio_perimetro/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 16821
      sha256: "6c5d45838ca511264c817254d2fbff7d76165303195d8b70b9f75bb7bf4cb7cb"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/cementerio_cementerio_perimetro/collection.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/cementerio_cementerio_perimetro/datapackage.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/cementerio_cementerio_perimetro/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.153503, -16.497753, -68.149104, -16.49559]
---

# cementerio_perimetro

Capa vectorial cementerio:cementerio_perimetro de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `cementerio:cementerio_perimetro`[^metadata]
- **Fuente:** [Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz](../services/lapaz_ssem.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_ssem_cementerio_cementerio_perimetro`](https://archive.org/details/geodatosbolivia_lapaz_ssem_cementerio_cementerio_perimetro)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.153503, -16.497753, -68.149104, -16.49559]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/cementerio_cementerio_perimetro/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_cementerio_cementerio_perimetro) (`https://archive.org/details/geodatosbolivia_lapaz_ssem_cementerio_cementerio_perimetro`).
[^metadata]: Metadatos de cementerio:cementerio_perimetro en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/cementerio_cementerio_perimetro/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/cementerio_cementerio_perimetro/datapackage.json`).
