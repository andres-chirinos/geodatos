---
type: "Dataset"
title: "UYUNI_SOLAR"
description: "Capa vectorial geonode:UYUNI_SOLAR de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_uyuni_solar"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_uyuni_solar)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_uyuni_solar/metadata.json"
    title: "Metadatos de geonode:UYUNI_SOLAR en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_uyuni_solar/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "UYUNI_SOLAR"
    alt_label:
      - "geonode:UYUNI_SOLAR"
      - "geodatosbolivia_mhe_geoportal_geonode_uyuni_solar"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_uyuni_solar/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3917
      sha256: "640c6cd582ce28977ceffec191023bef92d095aac124c349441d7c49d4382a71"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_uyuni_solar/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4488
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_uyuni_solar/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19664
      sha256: "b29efed7c99c2e73f62afebb4ab8caa51437b06932df1eb65de9af8a925e76fa"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_uyuni_solar/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_uyuni_solar/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_uyuni_solar/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.804223, -20.573162, -66.76728, -20.565065]
---

# UYUNI_SOLAR

Capa vectorial geonode:UYUNI_SOLAR de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:UYUNI_SOLAR`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_uyuni_solar`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_uyuni_solar)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 13
- **Extensión WGS84:** `[-66.804223, -20.573162, -66.76728, -20.565065]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_uyuni_solar/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_uyuni_solar) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_uyuni_solar`).
[^metadata]: Metadatos de geonode:UYUNI_SOLAR en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_uyuni_solar/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_uyuni_solar/datapackage.json`).
