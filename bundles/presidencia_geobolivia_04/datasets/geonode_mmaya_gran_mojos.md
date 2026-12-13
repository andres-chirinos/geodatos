---
type: "Dataset"
title: "Parque Municipal y Área Natural de Manejo Integrado \"Gran Mojos\" - GAM Loreto"
description: "Información geográfica del Área Protegida Municipal Parque Municipal y Área Natural de Manejo Integrado \"Gran Mojos\", con base legal Ley Municipal Nº 001/2017 de fecha 15 de febrero de 2017. Tiene por objetivo mantener muestras representativas de los ecosistemas de humedales y sabanas del municipio…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_gran_mojos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_gran_mojos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_gran_mojos/metadata.json"
    title: "Metadatos de geonode:mmaya_gran_mojos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_gran_mojos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Parque Municipal y Área Natural de Manejo Integrado \"Gran Mojos\" - GAM Loreto"
    alt_label:
      - "geonode:mmaya_gran_mojos"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_gran_mojos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_gran_mojos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 40066
      sha256: "7cfd7569014ad0636aad3b5b396a136d80f1a5638415d9534f2bea75bb352fab"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_gran_mojos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 81378
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_gran_mojos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 47282
      sha256: "f2f9f141faa37acb2e981fd9a23c9f3d6019a13593cd2b948532d76186be0b25"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_gran_mojos/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_gran_mojos/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_gran_mojos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.19396, -15.942731, -64.351836, -14.952292]
---

# Parque Municipal y Área Natural de Manejo Integrado "Gran Mojos" - GAM Loreto

Información geográfica del Área Protegida Municipal Parque Municipal y Área Natural de Manejo Integrado "Gran Mojos", con base legal Ley Municipal Nº 001/2017 de fecha 15 de febrero de 2017. Tiene por objetivo mantener muestras representativas de los ecosistemas de humedales y sabanas del municipio de Loreto del departamento de Beni.

## Ficha técnica

- **Capa original:** `geonode:mmaya_gran_mojos`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_gran_mojos`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_gran_mojos)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-65.19396, -15.942731, -64.351836, -14.952292]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_gran_mojos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_gran_mojos) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_gran_mojos`).
[^metadata]: Metadatos de geonode:mmaya_gran_mojos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_gran_mojos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_gran_mojos/datapackage.json`).
