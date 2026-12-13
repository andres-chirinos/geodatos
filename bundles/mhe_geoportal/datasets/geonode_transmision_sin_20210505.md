---
type: "Dataset"
title: "transmision_sin_20210505"
description: "Capa vectorial geonode:transmision_sin_20210505 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_transmision_sin_20210505"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_transmision_sin_20210505)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_transmision_sin_20210505/metadata.json"
    title: "Metadatos de geonode:transmision_sin_20210505 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_transmision_sin_20210505/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "transmision_sin_20210505"
    alt_label:
      - "geonode:transmision_sin_20210505"
      - "geodatosbolivia_mhe_geoportal_geonode_transmision_sin_20210505"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_transmision_sin_20210505/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 347666
      sha256: "2c4c642995c0d2c641c96ef3c4c4d2643bb110f3f418370d3af83b930e44f3a1"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_transmision_sin_20210505/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 874034
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_transmision_sin_20210505/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 101112
      sha256: "4910782267b878f2f2399a811d1af10e2ec1f9f68587dd1cef352be6b99c9dfb"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_transmision_sin_20210505/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_transmision_sin_20210505/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_transmision_sin_20210505/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.034084, -22.067686, -62.518619, -13.74719]
---

# transmision_sin_20210505

Capa vectorial geonode:transmision_sin_20210505 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:transmision_sin_20210505`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_transmision_sin_20210505`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_transmision_sin_20210505)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 267
- **Extensión WGS84:** `[-69.034084, -22.067686, -62.518619, -13.74719]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_transmision_sin_20210505/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_transmision_sin_20210505) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_transmision_sin_20210505`).
[^metadata]: Metadatos de geonode:transmision_sin_20210505 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_transmision_sin_20210505/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_transmision_sin_20210505/datapackage.json`).
