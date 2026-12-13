---
type: "Dataset"
title: "MT0"
description: "Capa vectorial geonode:MT0 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_mt0"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_mt0)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mt0/metadata.json"
    title: "Metadatos de geonode:MT0 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mt0/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "MT0"
    alt_label:
      - "geonode:MT0"
      - "geodatosbolivia_mhe_geoportal_geonode_mt0"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_mt0/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2682699
      sha256: "d7920ada3d5145d6dad7cc024805d99d33c1f3e9a59566c84d24be713dc67f0d"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_mt0/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 30837892
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_mt0/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 465122
      sha256: "90dcd14c7793df984b6cd6bfd05058c0d797258951d740ea824fe090735c0ea4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mt0/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mt0/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mt0/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.040651, -19.857005, -66.202178, -16.529543]
---

# MT0

Capa vectorial geonode:MT0 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:MT0`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_mt0`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_mt0)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 24088
- **Extensión WGS84:** `[-69.040651, -19.857005, -66.202178, -16.529543]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mt0/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_mt0) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_mt0`).
[^metadata]: Metadatos de geonode:MT0 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mt0/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mt0/datapackage.json`).
