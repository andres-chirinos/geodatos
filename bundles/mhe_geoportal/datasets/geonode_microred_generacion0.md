---
type: "Dataset"
title: "Microred_Generacion0"
description: "Capa vectorial geonode:Microred_Generacion0 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_microred_generacion0"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_microred_generacion0)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_microred_generacion0/metadata.json"
    title: "Metadatos de geonode:Microred_Generacion0 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_microred_generacion0/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Microred_Generacion0"
    alt_label:
      - "geonode:Microred_Generacion0"
      - "geodatosbolivia_mhe_geoportal_geonode_microred_generacion0"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_microred_generacion0/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3858
      sha256: "bd258acf8c96cb9df7441282391b27cc9b09bc4a1afb1e444f7d4a7d2b4a0834"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_microred_generacion0/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8487
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_microred_generacion0/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20842
      sha256: "bac9d43fae6c844d56b3e190d2df46ac67c276cf5c23da4163d3f25f37af0c54"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_microred_generacion0/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_microred_generacion0/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_microred_generacion0/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.068435, -21.968929, -58.806656, -10.058572]
---

# Microred_Generacion0

Capa vectorial geonode:Microred_Generacion0 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Microred_Generacion0`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_microred_generacion0`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_microred_generacion0)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 36
- **Extensión WGS84:** `[-68.068435, -21.968929, -58.806656, -10.058572]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_microred_generacion0/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_microred_generacion0) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_microred_generacion0`).
[^metadata]: Metadatos de geonode:Microred_Generacion0 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_microred_generacion0/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_microred_generacion0/datapackage.json`).
