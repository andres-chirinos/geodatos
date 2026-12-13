---
type: "Dataset"
title: "Media_Ten_20250"
description: "Capa vectorial geonode:Media_Ten_20250 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_media_ten_20250"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_media_ten_20250)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_media_ten_20250/metadata.json"
    title: "Metadatos de geonode:Media_Ten_20250 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_media_ten_20250/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Media_Ten_20250"
    alt_label:
      - "geonode:Media_Ten_20250"
      - "geodatosbolivia_mhe_geoportal_geonode_media_ten_20250"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_media_ten_20250/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 28235852
      sha256: "4ee30e4aed3df3668f8254049db5540390f146f3588aba705ecc87d473567eeb"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_media_ten_20250/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 84858794
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_media_ten_20250/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 4339698
      sha256: "f7ada35939e6a86f0be61f2e18f6a427336f22e50d2df4ee7bff979b2c31443c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_media_ten_20250/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_media_ten_20250/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_media_ten_20250/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.606243, -22.864231, -57.700456, -10.520685]
---

# Media_Ten_20250

Capa vectorial geonode:Media_Ten_20250 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Media_Ten_20250`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_media_ten_20250`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_media_ten_20250)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 341
- **Extensión WGS84:** `[-69.606243, -22.864231, -57.700456, -10.520685]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_media_ten_20250/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_media_ten_20250) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_media_ten_20250`).
[^metadata]: Metadatos de geonode:Media_Ten_20250 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_media_ten_20250/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_media_ten_20250/datapackage.json`).
