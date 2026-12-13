---
type: "Dataset"
title: "transmision_sin_20180416_2"
description: "Capa vectorial geonode:transmision_sin_20180416_2 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_transmision_sin_20180416_2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_transmision_sin_20180416_2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_transmision_sin_20180416_2/metadata.json"
    title: "Metadatos de geonode:transmision_sin_20180416_2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_transmision_sin_20180416_2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "transmision_sin_20180416_2"
    alt_label:
      - "geonode:transmision_sin_20180416_2"
      - "geodatosbolivia_mhe_geoportal_geonode_transmision_sin_20180416_2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_transmision_sin_20180416_2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 308455
      sha256: "378c4946c32c162069023e697d9dcaed0b1cbc9534d9c6b139928c469b9556df"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_transmision_sin_20180416_2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 776160
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_transmision_sin_20180416_2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 91558
      sha256: "59458df4df569835d4c8cc8aa07048977d626b502c7a786ea83d89ef2087aa7b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_transmision_sin_20180416_2/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_transmision_sin_20180416_2/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_transmision_sin_20180416_2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.034084, -22.067686, -62.715982, -13.74719]
---

# transmision_sin_20180416_2

Capa vectorial geonode:transmision_sin_20180416_2 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:transmision_sin_20180416_2`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_transmision_sin_20180416_2`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_transmision_sin_20180416_2)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 248
- **Extensión WGS84:** `[-69.034084, -22.067686, -62.715982, -13.74719]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_transmision_sin_20180416_2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_transmision_sin_20180416_2) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_transmision_sin_20180416_2`).
[^metadata]: Metadatos de geonode:transmision_sin_20180416_2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_transmision_sin_20180416_2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_transmision_sin_20180416_2/datapackage.json`).
