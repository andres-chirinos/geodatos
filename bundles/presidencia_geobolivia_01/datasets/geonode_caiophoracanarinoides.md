---
type: "Dataset"
title: "caiophoracanarinoides"
description: "Capa vectorial geonode:caiophoracanarinoides de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_caiophoracanarinoides"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_caiophoracanarinoides)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_caiophoracanarinoides/metadata.json"
    title: "Metadatos de geonode:caiophoracanarinoides en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_caiophoracanarinoides/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "caiophoracanarinoides"
    alt_label:
      - "geonode:caiophoracanarinoides"
      - "geodatosbolivia_presidencia_geobolivia_geonode_caiophoracanarinoides"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_caiophoracanarinoides/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 40451
      sha256: "c0fb13e98ea0eb04c2f0868f0476e9dac8223cd77d24fa6684aec9cbdd7377f0"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_caiophoracanarinoides/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1100042
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_caiophoracanarinoides/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 66842
      sha256: "d3842b30fa528723b70afaf40a91948d319e90eccd8eac038128a65dd2577201"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_caiophoracanarinoides/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_caiophoracanarinoides/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_caiophoracanarinoides/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-70.316661, -17.824998, -64.616661, -13.583331]
---

# caiophoracanarinoides

Capa vectorial geonode:caiophoracanarinoides de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:caiophoracanarinoides`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_caiophoracanarinoides`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_caiophoracanarinoides)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 916
- **Extensión WGS84:** `[-70.316661, -17.824998, -64.616661, -13.583331]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_caiophoracanarinoides/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_caiophoracanarinoides) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_caiophoracanarinoides`).
[^metadata]: Metadatos de geonode:caiophoracanarinoides en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_caiophoracanarinoides/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_caiophoracanarinoides/datapackage.json`).
