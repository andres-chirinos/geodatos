---
type: "Dataset"
title: "SolitudesSFV_15"
description: "Capa vectorial geonode:SolitudesSFV_15 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_solitudessfv_15"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_solitudessfv_15)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_solitudessfv_15/metadata.json"
    title: "Metadatos de geonode:SolitudesSFV_15 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_solitudessfv_15/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "SolitudesSFV_15"
    alt_label:
      - "geonode:SolitudesSFV_15"
      - "geodatosbolivia_mhe_geoportal_geonode_solitudessfv_15"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_solitudessfv_15/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 27056
      sha256: "c0c1cd18719fe26888f2c7ee6b05adedeecd7dcf0f6fb1d60021760118f84a7b"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_solitudessfv_15/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 133212
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_solitudessfv_15/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 31171
      sha256: "7fce296ad85d24f5537ce8814bda57dcbeafe35e76d493495da4270d7f9d9586"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_solitudessfv_15/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_solitudessfv_15/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_solitudessfv_15/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.02458, -21.784396, -62.629731, -10.056897]
---

# SolitudesSFV_15

Capa vectorial geonode:SolitudesSFV_15 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:SolitudesSFV_15`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_solitudessfv_15`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_solitudessfv_15)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 458
- **Extensión WGS84:** `[-69.02458, -21.784396, -62.629731, -10.056897]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_solitudessfv_15/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_solitudessfv_15) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_solitudessfv_15`).
[^metadata]: Metadatos de geonode:SolitudesSFV_15 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_solitudessfv_15/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_solitudessfv_15/datapackage.json`).
