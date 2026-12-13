---
type: "Dataset"
title: "Media_Ten_2024_2"
description: "Capa vectorial geonode:Media_Ten_2024_2 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_media_ten_2024_2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_media_ten_2024_2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_media_ten_2024_2/metadata.json"
    title: "Metadatos de geonode:Media_Ten_2024_2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_media_ten_2024_2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Media_Ten_2024_2"
    alt_label:
      - "geonode:Media_Ten_2024_2"
      - "geodatosbolivia_mhe_geoportal_geonode_media_ten_2024_2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_media_ten_2024_2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 28134707
      sha256: "de71b5149d5324489d12fd1ea913aa904cc31e6730ce353f69cee6bbde0f264d"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_media_ten_2024_2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 84643887
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_media_ten_2024_2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 4315101
      sha256: "683af652a5134991b31d693c76db96b4d68f8cb056dd1df72d6a2175b6a66ac6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_media_ten_2024_2/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_media_ten_2024_2/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_media_ten_2024_2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.606243, -22.864231, -57.700456, -10.520685]
---

# Media_Ten_2024_2

Capa vectorial geonode:Media_Ten_2024_2 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Media_Ten_2024_2`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_media_ten_2024_2`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_media_ten_2024_2)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 148
- **Extensión WGS84:** `[-69.606243, -22.864231, -57.700456, -10.520685]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_media_ten_2024_2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_media_ten_2024_2) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_media_ten_2024_2`).
[^metadata]: Metadatos de geonode:Media_Ten_2024_2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_media_ten_2024_2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_media_ten_2024_2/datapackage.json`).
