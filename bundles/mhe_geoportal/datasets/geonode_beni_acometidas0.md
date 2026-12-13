---
type: "Dataset"
title: "beni_acometidas0"
description: "Capa vectorial geonode:beni_acometidas0 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_beni_acometidas0"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_beni_acometidas0)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_beni_acometidas0/metadata.json"
    title: "Metadatos de geonode:beni_acometidas0 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_beni_acometidas0/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "beni_acometidas0"
    alt_label:
      - "geonode:beni_acometidas0"
      - "geodatosbolivia_mhe_geoportal_geonode_beni_acometidas0"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_beni_acometidas0/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2512600
      sha256: "363e89e0e9eba7cc41833eaac4b73b4f638c7145f721730eb26d8f35fa271209"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_beni_acometidas0/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 15523157
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_beni_acometidas0/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 393674
      sha256: "b885c50a1b5b7128196c798de4757f61a3ddcd1901ba096724f07634935cf044"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_beni_acometidas0/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_beni_acometidas0/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_beni_acometidas0/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.533241, -15.691554, -62.087034, -12.634566]
---

# beni_acometidas0

Capa vectorial geonode:beni_acometidas0 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:beni_acometidas0`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_beni_acometidas0`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_beni_acometidas0)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 52369
- **Extensión WGS84:** `[-67.533241, -15.691554, -62.087034, -12.634566]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_beni_acometidas0/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_beni_acometidas0) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_beni_acometidas0`).
[^metadata]: Metadatos de geonode:beni_acometidas0 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_beni_acometidas0/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_beni_acometidas0/datapackage.json`).
