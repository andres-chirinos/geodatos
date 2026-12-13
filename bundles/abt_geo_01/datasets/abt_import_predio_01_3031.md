---
type: "Dataset"
title: "import_predio_01_3031"
description: "Capa vectorial abt:import_predio_01_3031 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_predio_01_3031"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_predio_01_3031)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_predio_01_3031/metadata.json"
    title: "Metadatos de abt:import_predio_01_3031 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_predio_01_3031/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-09-11T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_predio_01_3031"
    alt_label:
      - "abt:import_predio_01_3031"
      - "geodatosbolivia_abt_geo_abt_import_predio_01_3031"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_predio_01_3031/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10798
      sha256: "689380b736255b7038a0f5aa83205fa147ff83ba526676952d59754a2ddce0e5"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_predio_01_3031/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2067
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_predio_01_3031/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 16984
      sha256: "1fe5e3876a4cebb4f94bf4c736abe1c2482f80677487d84ae9c1fb56c63864d5"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/abt_geo.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_predio_01_3031/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_predio_01_3031/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_predio_01_3031/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.636098, -17.633918, -63.616118, -17.617588]
---

# import_predio_01_3031

Capa vectorial abt:import_predio_01_3031 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_predio_01_3031`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_predio_01_3031`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_predio_01_3031)[^archive]
- **Fecha de archivado:** `2026-09-11`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-63.636098, -17.633918, -63.616118, -17.617588]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_predio_01_3031/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_predio_01_3031) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_predio_01_3031`).
[^metadata]: Metadatos de abt:import_predio_01_3031 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_predio_01_3031/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_predio_01_3031/datapackage.json`).
