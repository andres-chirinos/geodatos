---
type: "Dataset"
title: "USUARIOS"
description: "Capa vectorial geonode:USUARIOS de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_usuarios"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_usuarios)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_usuarios/metadata.json"
    title: "Metadatos de geonode:USUARIOS en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_usuarios/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "USUARIOS"
    alt_label:
      - "geonode:USUARIOS"
      - "geodatosbolivia_mhe_geoportal_geonode_usuarios"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_usuarios/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3124526
      sha256: "673ef1a9bb7a2cc60a3173fec8a4310462fcacd1b58ab5e529ff5d188aa60efe"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_usuarios/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 36578669
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_usuarios/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 537952
      sha256: "376a036f7a26bca060b68eff41c368976f6e3be7e17de1e9ad3d688e4b6abf7f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_usuarios/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_usuarios/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_usuarios/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.57141, -20.571985, -63.74251, -18.43218]
---

# USUARIOS

Capa vectorial geonode:USUARIOS de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:USUARIOS`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_usuarios`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_usuarios)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 108085
- **Extensión WGS84:** `[-65.57141, -20.571985, -63.74251, -18.43218]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_usuarios/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_usuarios) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_usuarios`).
[^metadata]: Metadatos de geonode:USUARIOS en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_usuarios/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_usuarios/datapackage.json`).
