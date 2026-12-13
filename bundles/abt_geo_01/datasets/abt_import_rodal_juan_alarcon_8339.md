---
type: "Dataset"
title: "import_rodal_juan_alarcon_8339"
description: "Capa vectorial abt:import_rodal_juan_alarcon_8339 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_rodal_juan_alarcon_8339"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_rodal_juan_alarcon_8339)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal_juan_alarcon_8339/metadata.json"
    title: "Metadatos de abt:import_rodal_juan_alarcon_8339 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal_juan_alarcon_8339/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_rodal_juan_alarcon_8339"
    alt_label:
      - "abt:import_rodal_juan_alarcon_8339"
      - "geodatosbolivia_abt_geo_abt_import_rodal_juan_alarcon_8339"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_rodal_juan_alarcon_8339/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 16116
      sha256: "49dbfb9b356609c8a94a297c5df64f54451973916b92f375b8b39cc5e9d6e5e3"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_rodal_juan_alarcon_8339/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 14407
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal_juan_alarcon_8339/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal_juan_alarcon_8339/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal_juan_alarcon_8339/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.363342, -18.961182, -65.359114, -18.95801]
---

# import_rodal_juan_alarcon_8339

Capa vectorial abt:import_rodal_juan_alarcon_8339 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_rodal_juan_alarcon_8339`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_rodal_juan_alarcon_8339`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_rodal_juan_alarcon_8339)[^archive]
- **Fecha de archivado:** `2026-12-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-65.363342, -18.961182, -65.359114, -18.95801]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal_juan_alarcon_8339/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_rodal_juan_alarcon_8339) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_rodal_juan_alarcon_8339`).
[^metadata]: Metadatos de abt:import_rodal_juan_alarcon_8339 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal_juan_alarcon_8339/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal_juan_alarcon_8339/datapackage.json`).
