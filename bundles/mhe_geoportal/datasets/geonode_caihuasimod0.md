---
type: "Dataset"
title: "caihuasimod0"
description: "Capa vectorial geonode:caihuasimod0 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_caihuasimod0"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_caihuasimod0)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_caihuasimod0/metadata.json"
    title: "Metadatos de geonode:caihuasimod0 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_caihuasimod0/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "caihuasimod0"
    alt_label:
      - "geonode:caihuasimod0"
      - "geodatosbolivia_mhe_geoportal_geonode_caihuasimod0"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_caihuasimod0/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9086
      sha256: "ffbe950ee2de2a051d8098397ec3925fd48a49705e88c03c3a798e5b728bb0bc"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_caihuasimod0/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 28361
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_caihuasimod0/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26900
      sha256: "800b954af4e8f6f5d8a2bab16ba3bb099f3d7517f50ca5e5af09e114e24f779c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_caihuasimod0/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_caihuasimod0/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_caihuasimod0/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.277524, -17.714122, -67.036618, -17.396487]
---

# caihuasimod0

Capa vectorial geonode:caihuasimod0 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:caihuasimod0`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_caihuasimod0`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_caihuasimod0)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 106
- **Extensión WGS84:** `[-67.277524, -17.714122, -67.036618, -17.396487]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_caihuasimod0/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_caihuasimod0) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_caihuasimod0`).
[^metadata]: Metadatos de geonode:caihuasimod0 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_caihuasimod0/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_caihuasimod0/datapackage.json`).
