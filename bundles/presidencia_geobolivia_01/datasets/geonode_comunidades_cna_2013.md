---
type: "Dataset"
title: "Censo Nacional Agropecuario 2013_ Bolivia"
description: "El mapa muestra a nivel de comunidades información del Censo Nacional Agropecuario realizado por el INE el año 2013 en el país, relacionada con temas; agrícola, cría de ganado o aves, recursos forestales, recolección o extracción de especies maderables y no maderables, caza y pesca. El objetivo del…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_comunidades_cna_2013"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_comunidades_cna_2013)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_comunidades_cna_2013/metadata.json"
    title: "Metadatos de geonode:comunidades_cna_2013 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_comunidades_cna_2013/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Censo Nacional Agropecuario 2013_ Bolivia"
    alt_label:
      - "geonode:comunidades_cna_2013"
      - "geodatosbolivia_presidencia_geobolivia_geonode_comunidades_cna_2013"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_comunidades_cna_2013/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4257521
      sha256: "0cfe4a802ac48a932adef0d0bd5c5656cd07c4193a31ea5f2c657e9c5e0c939a"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_comunidades_cna_2013/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 52277780
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_comunidades_cna_2013/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 582392
      sha256: "a005f68ed89a0bef999737b663ad1a481b4b72295628517dcd2922e1b43c7946"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_comunidades_cna_2013/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_comunidades_cna_2013/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_comunidades_cna_2013/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.555676, -22.851619, -57.564322, -9.678153]
---

# Censo Nacional Agropecuario 2013_ Bolivia

El mapa muestra a nivel de comunidades información del Censo Nacional Agropecuario realizado por el INE el año 2013 en el país, relacionada con temas; agrícola, cría de ganado o aves, recursos forestales, recolección o extracción de especies maderables y no maderables, caza y pesca. El objetivo del Censo es conocer la estructura actual productiva del sector en los niveles (municipal-departamental y nacional), cuyo propósito además es el de construir el marco estadístico para encuestas post-censales y fortalecer el sistema de información estadística del mismo y coadyuvar a la formulación de políticas, planes y estrategias que favorezcan al desarrollo del sector agropecuario. Información obtenida del Viceministerio de Defensa Civil el 29 de agosto del 2020.

## Ficha técnica

- **Capa original:** `geonode:comunidades_cna_2013`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_comunidades_cna_2013`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_comunidades_cna_2013)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 22393
- **Extensión WGS84:** `[-69.555676, -22.851619, -57.564322, -9.678153]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_comunidades_cna_2013/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_comunidades_cna_2013) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_comunidades_cna_2013`).
[^metadata]: Metadatos de geonode:comunidades_cna_2013 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_comunidades_cna_2013/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_comunidades_cna_2013/datapackage.json`).
