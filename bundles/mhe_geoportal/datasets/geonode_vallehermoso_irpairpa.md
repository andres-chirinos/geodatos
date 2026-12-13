---
type: "Dataset"
title: "VALLEHERMOSO_IRPAIRPA"
description: "Capa vectorial geonode:VALLEHERMOSO_IRPAIRPA de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mhe_geoportal"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_vallehermoso_irpairpa"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_vallehermoso_irpairpa)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_vallehermoso_irpairpa/metadata.json"
    title: "Metadatos de geonode:VALLEHERMOSO_IRPAIRPA en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_vallehermoso_irpairpa/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "VALLEHERMOSO_IRPAIRPA"
    alt_label:
      - "geonode:VALLEHERMOSO_IRPAIRPA"
      - "geodatosbolivia_mhe_geoportal_geonode_vallehermoso_irpairpa"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_vallehermoso_irpairpa/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9898
      sha256: "a1a677c1dcfc3717e319de381db76868c95a33e6f8c4aed304db29848058f0d8"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_vallehermoso_irpairpa/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 34126
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_vallehermoso_irpairpa/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26651
      sha256: "d8e4d881d7f02571dfeafe515bb0e63be0616c8cddb592e089eb623106c707c9"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mhe_geoportal.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_vallehermoso_irpairpa/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_vallehermoso_irpairpa/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_vallehermoso_irpairpa/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.293872, -17.742017, -66.11783, -17.42495]
---

# VALLEHERMOSO_IRPAIRPA

Capa vectorial geonode:VALLEHERMOSO_IRPAIRPA de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:VALLEHERMOSO_IRPAIRPA`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_vallehermoso_irpairpa`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_vallehermoso_irpairpa)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 129
- **Extensión WGS84:** `[-66.293872, -17.742017, -66.11783, -17.42495]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_vallehermoso_irpairpa/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_vallehermoso_irpairpa) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_vallehermoso_irpairpa`).
[^metadata]: Metadatos de geonode:VALLEHERMOSO_IRPAIRPA en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_vallehermoso_irpairpa/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_vallehermoso_irpairpa/datapackage.json`).
