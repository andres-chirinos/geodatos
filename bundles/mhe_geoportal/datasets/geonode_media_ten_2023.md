---
type: "Dataset"
title: "Media_Ten_2023"
description: "Capa vectorial geonode:Media_Ten_2023 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_media_ten_2023"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_media_ten_2023)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_media_ten_2023/metadata.json"
    title: "Metadatos de geonode:Media_Ten_2023 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_media_ten_2023/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Media_Ten_2023"
    alt_label:
      - "geonode:Media_Ten_2023"
      - "geodatosbolivia_mhe_geoportal_geonode_media_ten_2023"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_media_ten_2023/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 16913670
      sha256: "afeb4c52e1a1da4eeb48433c41baaaaf385ffa174d695136ba91bf85660ea484"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_media_ten_2023/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 44273596
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_media_ten_2023/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 3770121
      sha256: "b418e47d0d3597719f48f59137596a85853ad50538d01b7282c732e1b977afd2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_media_ten_2023/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_media_ten_2023/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_media_ten_2023/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.606243, -22.865041, -57.700456, -10.522061]
---

# Media_Ten_2023

Capa vectorial geonode:Media_Ten_2023 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Media_Ten_2023`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_media_ten_2023`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_media_ten_2023)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 653
- **Extensión WGS84:** `[-69.606243, -22.865041, -57.700456, -10.522061]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_media_ten_2023/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_media_ten_2023) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_media_ten_2023`).
[^metadata]: Metadatos de geonode:Media_Ten_2023 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_media_ten_2023/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_media_ten_2023/datapackage.json`).
