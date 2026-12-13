---
type: "Dataset"
title: "Catastro Lotes Certificados"
description: "Capa vectorial catastro:lotesCertificados de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_catastro_lotescertificados"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_catastro_lotescertificados)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_lotescertificados/metadata.json"
    title: "Metadatos de catastro:lotesCertificados en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_lotescertificados/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-09-21T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Catastro Lotes Certificados"
    alt_label:
      - "catastro:lotesCertificados"
      - "geodatosbolivia_lapaz_sit_catastro_lotescertificados"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_catastro_lotescertificados/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 998121
      sha256: "e072245b99d1b6a585ff8c9c226309d4aa791bec391d01f1ef5e195e0e072c64"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_catastro_lotescertificados/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4422721
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_catastro_lotescertificados/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 240636
      sha256: "8df5e66ca394f17e41b921cb3fd2e8bb6a418fa030990001e75740ab4f4f0e5c"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_lotescertificados/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_lotescertificados/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_lotescertificados/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.17068, -16.596704, -67.726345, -15.861864]
---

# Catastro Lotes Certificados

Capa vectorial catastro:lotesCertificados de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `catastro:lotesCertificados`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_catastro_lotescertificados`](https://archive.org/details/geodatosbolivia_lapaz_sit_catastro_lotescertificados)[^archive]
- **Fecha de archivado:** `2026-09-21`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5000
- **Extensión WGS84:** `[-68.17068, -16.596704, -67.726345, -15.861864]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_lotescertificados/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_catastro_lotescertificados) (`https://archive.org/details/geodatosbolivia_lapaz_sit_catastro_lotescertificados`).
[^metadata]: Metadatos de catastro:lotesCertificados en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_lotescertificados/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_lotescertificados/datapackage.json`).
