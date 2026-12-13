---
type: "Dataset"
title: "BOL_roads"
description: "Capa vectorial geonode:BOL_roads de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_bol_roads"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_bol_roads)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_bol_roads/metadata.json"
    title: "Metadatos de geonode:BOL_roads en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_bol_roads/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "BOL_roads"
    alt_label:
      - "geonode:BOL_roads"
      - "geodatosbolivia_mhe_geoportal_geonode_bol_roads"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_bol_roads/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 361711
      sha256: "e67c0088dca7d9b538b9736dabd740fa3d229dcf454fed005accc87a901389de"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_bol_roads/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1171566
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_bol_roads/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 180793
      sha256: "f9b3ab2dd2e19a329961bbe93985c4ff73381642832302bc486b04cafe0c3f9b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_bol_roads/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_bol_roads/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_bol_roads/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.552783, -22.871406, -57.707438, -9.685965]
---

# BOL_roads

Capa vectorial geonode:BOL_roads de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:BOL_roads`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_bol_roads`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_bol_roads)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1735
- **Extensión WGS84:** `[-69.552783, -22.871406, -57.707438, -9.685965]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_bol_roads/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_bol_roads) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_bol_roads`).
[^metadata]: Metadatos de geonode:BOL_roads en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_bol_roads/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_bol_roads/datapackage.json`).
