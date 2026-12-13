---
type: "Dataset"
title: "Bolivia_Noche_2017"
description: "Capa vectorial geonode:Bolivia_Noche_2017 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_bolivia_noche_2017"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_bolivia_noche_2017)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_bolivia_noche_2017/metadata.json"
    title: "Metadatos de geonode:Bolivia_Noche_2017 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_bolivia_noche_2017/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Bolivia_Noche_2017"
    alt_label:
      - "geonode:Bolivia_Noche_2017"
      - "geodatosbolivia_mhe_geoportal_geonode_bolivia_noche_2017"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_bolivia_noche_2017/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 170934
      sha256: "28f16d8f9dbcdd42d3a8842e98c8fbf6945ff1f4ffd856c1b9a1380b002b90a7"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_bolivia_noche_2017/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 635042
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_bolivia_noche_2017/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 97867
      sha256: "2ededcfaf30c8c60f30fdcb392b1adcc5173eacb02d1215e8741a1fe3d1e1bb8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_bolivia_noche_2017/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_bolivia_noche_2017/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_bolivia_noche_2017/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.574807, -22.751617, -57.598453, -9.703248]
---

# Bolivia_Noche_2017

Capa vectorial geonode:Bolivia_Noche_2017 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Bolivia_Noche_2017`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_bolivia_noche_2017`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_bolivia_noche_2017)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1806
- **Extensión WGS84:** `[-69.574807, -22.751617, -57.598453, -9.703248]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_bolivia_noche_2017/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_bolivia_noche_2017) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_bolivia_noche_2017`).
[^metadata]: Metadatos de geonode:Bolivia_Noche_2017 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_bolivia_noche_2017/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_bolivia_noche_2017/datapackage.json`).
