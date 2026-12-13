---
type: "Dataset"
title: "RED_MT"
description: "Capa vectorial geonode:RED_MT de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_red_mt"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_red_mt)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_red_mt/metadata.json"
    title: "Metadatos de geonode:RED_MT en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_red_mt/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "RED_MT"
    alt_label:
      - "geonode:RED_MT"
      - "geodatosbolivia_mhe_geoportal_geonode_red_mt"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_red_mt/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3828926
      sha256: "7d2b079b8972020d63005fda3c3c650202e02384fbec6bdb8c94db7ace0edaef"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_red_mt/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 63347792
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_red_mt/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 633012
      sha256: "340f798eeb82d1123746746d7486cfb4c34fd90eeb6f02a9e8a83a863c278a99"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_red_mt/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_red_mt/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_red_mt/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.040685, -19.857005, -66.202182, -16.553507]
---

# RED_MT

Capa vectorial geonode:RED_MT de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:RED_MT`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_red_mt`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_red_mt)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 52729
- **Extensión WGS84:** `[-69.040685, -19.857005, -66.202182, -16.553507]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_red_mt/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_red_mt) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_red_mt`).
[^metadata]: Metadatos de geonode:RED_MT en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_red_mt/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_red_mt/datapackage.json`).
