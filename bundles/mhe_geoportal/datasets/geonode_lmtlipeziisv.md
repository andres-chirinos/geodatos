---
type: "Dataset"
title: "LMTLipezIISV"
description: "Capa vectorial geonode:LMTLipezIISV de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_lmtlipeziisv"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_lmtlipeziisv)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lmtlipeziisv/metadata.json"
    title: "Metadatos de geonode:LMTLipezIISV en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lmtlipeziisv/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "LMTLipezIISV"
    alt_label:
      - "geonode:LMTLipezIISV"
      - "geodatosbolivia_mhe_geoportal_geonode_lmtlipeziisv"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_lmtlipeziisv/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 70072
      sha256: "0a351c3dba0cfec6364f64bcf5f744fd3811ae8def46df3acbdfa792c8b41040"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_lmtlipeziisv/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 443073
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_lmtlipeziisv/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 59887
      sha256: "e211c4c4645b93ea3286b6422381eac52d1cc046733d2ee3489eb8ede288c9ea"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lmtlipeziisv/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lmtlipeziisv/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lmtlipeziisv/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.303943, -21.95323, -66.175598, -20.82921]
---

# LMTLipezIISV

Capa vectorial geonode:LMTLipezIISV de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:LMTLipezIISV`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_lmtlipeziisv`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_lmtlipeziisv)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1246
- **Extensión WGS84:** `[-67.303943, -21.95323, -66.175598, -20.82921]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lmtlipeziisv/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_lmtlipeziisv) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_lmtlipeziisv`).
[^metadata]: Metadatos de geonode:LMTLipezIISV en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lmtlipeziisv/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lmtlipeziisv/datapackage.json`).
