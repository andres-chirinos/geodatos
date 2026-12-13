---
type: "Dataset"
title: "MediaTen_2020_UTMz20"
description: "Capa vectorial geonode:MediaTen_2020_UTMz20 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_mediaten_2020_utmz20"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_mediaten_2020_utmz20)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mediaten_2020_utmz20/metadata.json"
    title: "Metadatos de geonode:MediaTen_2020_UTMz20 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mediaten_2020_utmz20/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "MediaTen_2020_UTMz20"
    alt_label:
      - "geonode:MediaTen_2020_UTMz20"
      - "geodatosbolivia_mhe_geoportal_geonode_mediaten_2020_utmz20"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_mediaten_2020_utmz20/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 17458732
      sha256: "ea7d7a4510042aaeb9c7bf602f1f26bfeef7f7377df2bd38f098edcf7fe57677"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_mediaten_2020_utmz20/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 50387352
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_mediaten_2020_utmz20/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 3448363
      sha256: "5c85e7c59483ef43329f4a6d70d6f560a6252c9d11f837f8a7f0d142b2e09af6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mediaten_2020_utmz20/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mediaten_2020_utmz20/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mediaten_2020_utmz20/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.593128, -22.865041, -57.700456, -10.522061]
---

# MediaTen_2020_UTMz20

Capa vectorial geonode:MediaTen_2020_UTMz20 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:MediaTen_2020_UTMz20`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_mediaten_2020_utmz20`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_mediaten_2020_utmz20)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 732
- **Extensión WGS84:** `[-69.593128, -22.865041, -57.700456, -10.522061]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mediaten_2020_utmz20/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_mediaten_2020_utmz20) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_mediaten_2020_utmz20`).
[^metadata]: Metadatos de geonode:MediaTen_2020_UTMz20 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mediaten_2020_utmz20/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mediaten_2020_utmz20/datapackage.json`).
