---
type: "Dataset"
title: "Clientes_b"
description: "Capa vectorial geonode:Clientes_b de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_clientes_b"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_clientes_b)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_clientes_b/metadata.json"
    title: "Metadatos de geonode:Clientes_b en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_clientes_b/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Clientes_b"
    alt_label:
      - "geonode:Clientes_b"
      - "geodatosbolivia_mhe_geoportal_geonode_clientes_b"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_clientes_b/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 18740505
      sha256: "89b4fea251db09c75831577b35cd63e4432e6fd04629ab971b01babb66c27fda"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_clientes_b/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 105844261
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_clientes_b/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 4016545
      sha256: "e42f3b5d696324656588dfcd584c6f6765adea62055e17a65b1dca31fdaf27bd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_clientes_b/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_clientes_b/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_clientes_b/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.965849, -18.54931, -64.249546, -16.429453]
---

# Clientes_b

Capa vectorial geonode:Clientes_b de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Clientes_b`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_clientes_b`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_clientes_b)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 567871
- **Extensión WGS84:** `[-66.965849, -18.54931, -64.249546, -16.429453]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_clientes_b/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_clientes_b) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_clientes_b`).
[^metadata]: Metadatos de geonode:Clientes_b en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_clientes_b/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_clientes_b/datapackage.json`).
