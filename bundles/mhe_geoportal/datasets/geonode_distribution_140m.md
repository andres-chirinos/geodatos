---
type: "Dataset"
title: "DISTRIBUTION_140m"
description: "Capa vectorial geonode:DISTRIBUTION_140m de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_distribution_140m"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_distribution_140m)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_distribution_140m/metadata.json"
    title: "Metadatos de geonode:DISTRIBUTION_140m en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_distribution_140m/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "DISTRIBUTION_140m"
    alt_label:
      - "geonode:DISTRIBUTION_140m"
      - "geodatosbolivia_mhe_geoportal_geonode_distribution_140m"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_distribution_140m/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 20338958
      sha256: "becae8f8e5f70b7e142722cb3766a4942d282e0e1dc4130795a6c444a78ec30b"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_distribution_140m/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 601317411
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_distribution_140m/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 14958801
      sha256: "aa52d6c00d341929b9532a0041f11c074c12994562eea6c5bffc102a9a0b5399"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_distribution_140m/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_distribution_140m/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_distribution_140m/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.632, -22.895, -57.464, -12.923]
---

# DISTRIBUTION_140m

Capa vectorial geonode:DISTRIBUTION_140m de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:DISTRIBUTION_140m`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_distribution_140m`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_distribution_140m)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1000000
- **Extensión WGS84:** `[-69.632, -22.895, -57.464, -12.923]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_distribution_140m/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_distribution_140m) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_distribution_140m`).
[^metadata]: Metadatos de geonode:DISTRIBUTION_140m en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_distribution_140m/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_distribution_140m/datapackage.json`).
