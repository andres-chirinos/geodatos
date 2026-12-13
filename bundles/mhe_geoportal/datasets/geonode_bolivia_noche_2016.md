---
type: "Dataset"
title: "Bolivia_Noche_2016"
description: "Capa vectorial geonode:Bolivia_Noche_2016 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_bolivia_noche_2016"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_bolivia_noche_2016)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_bolivia_noche_2016/metadata.json"
    title: "Metadatos de geonode:Bolivia_Noche_2016 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_bolivia_noche_2016/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Bolivia_Noche_2016"
    alt_label:
      - "geonode:Bolivia_Noche_2016"
      - "geodatosbolivia_mhe_geoportal_geonode_bolivia_noche_2016"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_bolivia_noche_2016/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 143893
      sha256: "6c80b238744b0ce5da181874fc25065cb63461f6bf20ad6994570ac9ffb3c571"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_bolivia_noche_2016/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 525359
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_bolivia_noche_2016/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 84995
      sha256: "4bbadc375bd4c1451d2530800c97d0ee1a341a161f862f4980bb32c2eda358fa"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_bolivia_noche_2016/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_bolivia_noche_2016/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_bolivia_noche_2016/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.574807, -22.752322, -57.698092, -9.703813]
---

# Bolivia_Noche_2016

Capa vectorial geonode:Bolivia_Noche_2016 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Bolivia_Noche_2016`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_bolivia_noche_2016`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_bolivia_noche_2016)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1475
- **Extensión WGS84:** `[-69.574807, -22.752322, -57.698092, -9.703813]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_bolivia_noche_2016/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_bolivia_noche_2016) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_bolivia_noche_2016`).
[^metadata]: Metadatos de geonode:Bolivia_Noche_2016 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_bolivia_noche_2016/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_bolivia_noche_2016/datapackage.json`).
