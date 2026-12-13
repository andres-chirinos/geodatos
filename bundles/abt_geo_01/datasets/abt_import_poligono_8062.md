---
type: "Dataset"
title: "import_poligono_8062"
description: "Capa vectorial abt:import_poligono_8062 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_poligono_8062"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_poligono_8062)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_poligono_8062/metadata.json"
    title: "Metadatos de abt:import_poligono_8062 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_poligono_8062/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-10T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_poligono_8062"
    alt_label:
      - "abt:import_poligono_8062"
      - "geodatosbolivia_abt_geo_abt_import_poligono_8062"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_poligono_8062/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7195
      sha256: "552b6f4f6268ec0a8e7f4ad8e593e40f12a1a8031463a2fa6e566a989e12eebc"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_poligono_8062/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2786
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_poligono_8062/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_poligono_8062/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_poligono_8062/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.349397, -17.536237, -65.342178, -17.52963]
---

# import_poligono_8062

Capa vectorial abt:import_poligono_8062 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_poligono_8062`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_poligono_8062`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_poligono_8062)[^archive]
- **Fecha de archivado:** `2026-12-10`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.349397, -17.536237, -65.342178, -17.52963]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_poligono_8062/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_poligono_8062) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_poligono_8062`).
[^metadata]: Metadatos de abt:import_poligono_8062 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_poligono_8062/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_poligono_8062/datapackage.json`).
