---
type: "Dataset"
title: "DEGURBA 2024 Nivel L2"
description: "La metodología DEGURBA (Degree of Urbanisation / Grado de Urbanización) es un estándar internacional que clasifica todo el territorio en categorías de urbanización utilizando la densidad de población como criterio principal, aplicado sobre una grilla geo-estadística uniforme (celdas de 1 km2). El N…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "ine_idg"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_ine_idg_degurba_degurba_2024_nivel_l2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_ine_idg_degurba_degurba_2024_nivel_l2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/degurba_degurba_2024_nivel_l2/metadata.json"
    title: "Metadatos de DEGURBA:DEGURBA 2024 Nivel L2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/degurba_degurba_2024_nivel_l2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "DEGURBA 2024 Nivel L2"
    alt_label:
      - "DEGURBA:DEGURBA 2024 Nivel L2"
      - "geodatosbolivia_ine_idg_degurba_degurba_2024_nivel_l2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_degurba_degurba_2024_nivel_l2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2090069
      sha256: "803e0e282682f8c8d9f299c740e64f8f085d36d577360390c78507ab33b79b87"
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_degurba_degurba_2024_nivel_l2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10469017
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_degurba_degurba_2024_nivel_l2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1168277
      sha256: "94bcdd1b7ff25e4937dc562323aceba548c51c965e9a27ce53d88a62da139415"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/ine_idg.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/degurba_degurba_2024_nivel_l2/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/degurba_degurba_2024_nivel_l2/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/degurba_degurba_2024_nivel_l2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# DEGURBA 2024 Nivel L2

La metodología DEGURBA (Degree of Urbanisation / Grado de Urbanización) es un estándar internacional que clasifica todo el territorio en categorías de urbanización utilizando la densidad de población como criterio principal, aplicado sobre una grilla geo-estadística uniforme (celdas de 1 km2).
El Nivel L2 del DEGURBA proporciona una subclasificación más detallada que el Nivel L1, combinando dos dimensiones clave: la densidad de población por celda y el tamaño total de la agrupación. Este nivel de detalle permite una diferenciación más precisa de los entornos urbanos y rurales, dividiendo las áreas en 8 categorías que son: Agua, Ciudad, Ciudad densa, Ciudad semidensa, Pueblo, Área rural dispersa, Área rural muy dispersa y Área sub urbana o periurbana. Según datos CPV 2024.

## Ficha técnica

- **Capa original:** `DEGURBA:DEGURBA 2024 Nivel L2`[^metadata]
- **Fuente:** [Infraestructura de Datos Geoestadísticos del INE](../services/ine_idg.md)
- **Ítem Archive.org:** [`geodatosbolivia_ine_idg_degurba_degurba_2024_nivel_l2`](https://archive.org/details/geodatosbolivia_ine_idg_degurba_degurba_2024_nivel_l2)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 16105
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/degurba_degurba_2024_nivel_l2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_ine_idg_degurba_degurba_2024_nivel_l2) (`https://archive.org/details/geodatosbolivia_ine_idg_degurba_degurba_2024_nivel_l2`).
[^metadata]: Metadatos de DEGURBA:DEGURBA 2024 Nivel L2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/degurba_degurba_2024_nivel_l2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/degurba_degurba_2024_nivel_l2/datapackage.json`).
