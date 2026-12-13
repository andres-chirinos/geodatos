---
type: "Dataset"
title: "Elect_cna_2013"
description: "Capa vectorial geonode:Elect_cna_2013 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_elect_cna_2013"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_elect_cna_2013)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_elect_cna_2013/metadata.json"
    title: "Metadatos de geonode:Elect_cna_2013 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_elect_cna_2013/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Elect_cna_2013"
    alt_label:
      - "geonode:Elect_cna_2013"
      - "geodatosbolivia_mhe_geoportal_geonode_elect_cna_2013"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_elect_cna_2013/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1222929
      sha256: "72d334ee4fb848ff8628ff68fbc434e6cf2b487c6757923c6813431356fe301b"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_elect_cna_2013/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9086720
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_elect_cna_2013/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 367635
      sha256: "042a6e59d9e18c2cfcd5a36b6d9ffdbda4919bcc5dd22d313d880f97bdd6993a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_elect_cna_2013/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_elect_cna_2013/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_elect_cna_2013/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.555676, -22.851619, -57.564322, -9.678153]
---

# Elect_cna_2013

Capa vectorial geonode:Elect_cna_2013 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Elect_cna_2013`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_elect_cna_2013`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_elect_cna_2013)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 19201
- **Extensión WGS84:** `[-69.555676, -22.851619, -57.564322, -9.678153]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_elect_cna_2013/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_elect_cna_2013) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_elect_cna_2013`).
[^metadata]: Metadatos de geonode:Elect_cna_2013 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_elect_cna_2013/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_elect_cna_2013/datapackage.json`).
